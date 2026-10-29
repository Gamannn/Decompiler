pragma solidity ^0.5.12;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

interface IERC20 {

    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract TokenWrapper {
    function isOwner() public view returns (bool);
    using SafeMath for uint256;
    address payable public owner;
    ERC20 public token;
    address public tokenHolder;
    uint256 public rate;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(isOwner());
        _;
    }
}

contract ERC20 is IERC20, TokenWrapper {
    event Withdrawal(address, uint256);
    using SafeMath for uint256;
    mapping (address => uint256) private _balances;
    mapping (address => mapping (address => uint256)) private _allowed;
    uint256 private _totalSupply;

    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function balanceOf(address owner) public view returns (uint256) {
        return _balances[owner];
    }
    function allowance(address owner, address spender) public view returns (uint256) {
        return _allowed[owner][spender];
    }
    function transfer(address to, uint256 value) public returns (bool) {
        _transfer(msg.sender, to, value);
        return true;
    }
    function approve(address spender, uint256 value) public returns (bool) {
        require(spender != address(0));

        _allowed[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address from, address to, uint256 value) public returns (bool) {
        _allowed[from][msg.sender] = _allowed[from][msg.sender].sub(value);
        _transfer(from, to, value);
        emit Approval(from, msg.sender, _allowed[from][msg.sender]);
        return true;
    }
    function increaseAllowance(address spender, uint256 addedValue) public returns (bool) {
        require(spender != address(0));

        _allowed[msg.sender][spender] = _allowed[msg.sender][spender].add(addedValue);
        emit Approval(msg.sender, spender, _allowed[msg.sender][spender]);
        return true;
    }
    function decreaseAllowance(address spender, uint256 subtractedValue) public returns (bool) {
        require(spender != address(0));

        _allowed[msg.sender][spender] = _allowed[msg.sender][spender].sub(subtractedValue);
        emit Approval(msg.sender, spender, _allowed[msg.sender][spender]);
        return true;
    }
    function _transfer(address from, address to, uint256 value) internal {
        require(to != address(0));

        _balances[from] = _balances[from].sub(value);
        _balances[to] = _balances[to].add(value);
        emit Transfer(from, to, value);
    }
    function _mint(address account, uint256 value) internal {
        require(account != address(0));

        _totalSupply = _totalSupply.add(value);
        _balances[account] = _balances[account].add(value);
        emit Transfer(address(0), account, value);
    }
    function _burn(address account, uint256 value) internal {
        require(account != address(0));

        _totalSupply = _totalSupply.sub(value);
        _balances[account] = _balances[account].sub(value);
        emit Transfer(account, address(0), value);
    }
    function _burnFrom(address account, uint256 value) internal {
        _allowed[account][msg.sender] = _allowed[account][msg.sender].sub(value);
        _burn(account, value);
        emit Approval(account, msg.sender, _allowed[account][msg.sender]);
    }
    function setRate(uint256 _rate) external onlyOwner {
        rate = _rate;
    }
    function withdrawEther(address payable _to, uint256 _value) external onlyOwner {
        require(_to != address(0));
        require(_value <= address(this).balance);
        _to.transfer(_value);
        emit Withdrawal(_to, _value);
    }
    function withdrawTokensTransferFrom(address tokenAddress, address from, address to, uint256 amount) external onlyOwner {
        require(token.transferFrom(from, to, amount));
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipTransferred(owner, address(0));
        owner = address(0);
    }
    function withdrawTokensApprove(address tokenAddress, address to, uint256 amount) public onlyOwner {
        require(token.approve(tokenAddress, amount));
    }
    function isOwner() public view returns (bool) {
        return msg.sender == owner;
    }
    function tokenFallback(address from_, uint256 value_, bytes calldata data_) external {
        require(msg.sender == address(token));
        require(data_.length <= 32);

        uint256 tokens = value_.mul(rate);
        require(tokens > 0, "SafeMath: division by zero");

        address payable beneficiary = address(uint160(from_));
        require(tokens <= address(this).balance, "Insufficient funds");

        bool sent = beneficiary.send(tokens);
        require(sent);

        if (tokenHolder != address(0)) {
            token.transfer(tokenHolder, value_);
        }

        emit Withdrawal(from_, value_, tokens);
    }
    function withdrawTokensTransfer(address tokenAddress, address to, uint256 amount) public onlyOwner {
        ERC20(tokenAddress).transfer(to, amount);
    }
    function setTokenHolder(address _tokenHolder) public onlyOwner {
        tokenHolder = _tokenHolder;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () external payable {}
}

