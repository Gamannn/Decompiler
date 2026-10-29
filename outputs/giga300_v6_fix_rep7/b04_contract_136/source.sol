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

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract TokenSale {
    function isOwner() public view returns(bool);
    using SafeMath for uint256;
    address public owner;
    ERC20 public token;
    address public tokenHolder;
    uint256 public rate;
    bool private reentrancyLock = false;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(isOwner());
      _;
    }
    modifier nonReentrant() {
        require(!reentrancyLock);
        reentrancyLock = true;
        _;
        reentrancyLock = false;
    }
}

contract ERC20 is IERC20, TokenSale {
    event Withdrawal(address, uint256);
    using SafeMath for uint256;
    mapping (address => uint256) private _balances;
    mapping (address => mapping (address => uint256)) private _allowed;
    uint256 private _totalSupply;
    event TokensPurchased(address indexed purchaser, uint256 value, uint256 weiAmount);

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
    function _approve(address owner, address spender, uint256 value) internal {
        require(spender != address(0));
        require(owner != address(0));

        _allowed[owner][spender] = value;
        emit Approval(owner, spender, value);
    }
    function _burnFrom(address account, uint256 value) internal {
        _allowance(account, msg.sender).sub(value);
        _burn(account, value);
    }
    function _allowance(address owner, address spender) internal returns (uint256) {
        _allowed[owner][spender] = _allowed[owner][spender].sub(value);
        emit Approval(owner, spender, _allowed[owner][spender]);
        return _allowed[owner][spender];
    }
    function setRate(uint256 _rate) external onlyOwner {
        rate = _rate;
    }
    function withdrawEther(address payable receiver, uint256 amount) external onlyOwner {
        require(receiver != address(0));
        require(amount <= address(this).balance);
        receiver.transfer(amount);
        emit Withdrawal(receiver, amount);
    }
    function withdrawTokensTransferFrom(address tokenAddress, address user, address receiver, uint256 amount) external onlyOwner {
        require(token.transferFrom(tokenAddress, receiver, amount));
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipTransferred(owner, address(0));
      owner = address(0);
    }
    function withdrawTokensApprove(address tokenAddress, address beneficiary, uint256 amount) external onlyOwner {
        ERC20(tokenAddress).approve(beneficiary, amount);
    }
    function isOwner() public view returns(bool) {
      return msg.sender == owner;
    }
    function tokenFallback(address _from, uint256 _value, bytes calldata _data) external payable {
        require(msg.sender == address(token));
        require(_data.length == 0);
        uint256 weiAmount = _value.mul(rate);
        require(weiAmount > 0);
        address payable wallet = address(this);
        require(wallet.balance >= weiAmount);
        wallet.transfer(weiAmount);
        if (tokenHolder != address(0)) {
            token.transfer(tokenHolder, _value);
        }
        emit TokensPurchased(_from, _value, weiAmount);
    }
    function withdrawTokensTransfer(address _tokenAddress, address _to, uint256 _value) external onlyOwner {
        ERC20(_tokenAddress).transfer(_to, _value);
    }
    function setTokenHolder(address _tokenHolder) external onlyOwner {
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
