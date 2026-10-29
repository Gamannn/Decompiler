pragma solidity ^0.5.2;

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

contract TokenERC20 {
    using SafeMath for uint256;
    address public owner;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 public totalSupply;
    uint256 public minInvestment;
    uint256 public loanSize;
    uint256 public withdrawalSize;
    uint256 public rate;
    uint256 public totalInvested;
    address public loaner;
    string public name;
    string public symbol;
    uint8 public decimals;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(isOwner());
      _;
    }
    event Withdrawal(address indexed sender, uint amount);

    function approve(address _spender, uint256 _value) public returns (bool) {
        _approve(msg.sender, _spender, _value);
        return true;
    }
    function _approve(address owner, address spender, uint256 amount) internal {
        require(owner != address(0), "ERC20: approve from the zero address");
        require(spender != address(0), "ERC20: approve to the zero address");

        allowed[owner][spender] = amount;
        emit Approval(owner, spender, amount);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        _transfer(_from, _to, _value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Approval(_from, msg.sender, allowed[_from][msg.sender]);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {
        require(_to != address(0), "ERC20: transfer to the zero address");
        require(_value <= balances[_from]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function returnDebt() external payable {
        withdrawalSize += msg.value;
        emit Withdrawal(msg.sender, msg.value);
    }
    function withdraw(uint256 amount) external {
        require(withdrawalSize > 0, "SafeMath: division by zero");
        uint256 tokensToWithdraw = amount.div(loanSize);
        require(tokensToWithdraw <= withdrawalSize, "SafeMath: subtraction overflow");

        msg.sender.transfer(tokensToWithdraw);
        withdrawalSize = withdrawalSize.sub(tokensToWithdraw);
        balances[msg.sender] = balances[msg.sender].sub(amount);
        emit Transfer(msg.sender, address(0), amount);
        emit Withdrawal(msg.sender, amount);
    }
    function safeTransfer(address tokenAddress, address to, uint256 amount) internal {
        require(to != address(0));
        IERC20(tokenAddress).transfer(to, amount);
    }
    function safeApprove(address tokenAddress, address spender, uint256 amount) internal {
        require(spender != address(0));

        IERC20(tokenAddress).approve(spender, amount);
    }
    function safeTransferFrom(address tokenAddress, address from, address to, uint256 amount) internal {
        require(to != address(0));

        IERC20(tokenAddress).transferFrom(from, to, amount);
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns (uint256 z) {
        require((z = x + y) >= x);
    }
    function safeSub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        require((z = x - y) <= x);
    }
    function safeMul(uint256 x, uint256 y) internal pure returns (uint256 z) {
        if (x == 0) {
          return 0;
        }
        require((z = x * y) / x == y);
    }
    function loan(uint256 amount) external {
        require(msg.sender == loaner, "Ownable: caller is not the owner");
        require(amount <= loanSize, "amount overflow");

        loaner.transfer(amount);
        loanSize = loanSize.sub(amount);
        emit Transfer(loaner, msg.sender, amount);
    }
    function increaseAllowance(address _spender, uint256 _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipTransferred(owner, address(0));
      owner = address(0);
    }
    function isOwner() public view returns (bool) {
        return msg.sender == owner;
    }
    function decreaseAllowance(address _spender, uint256 _subtractedValue) public returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].sub(_subtractedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function getLoanSize() public view returns (uint256) {
        return loanSize;
    }
    function buyTokens() external payable {
        require(msg.value > minInvestment, "SafeMath: multiplication overflow");

        mint(msg.sender, msg.value.mul(rate));

        loanSize = loanSize.sub(msg.value);
        totalInvested = totalInvested.add(msg.value);
    }
    function mint(address account, uint256 amount) internal {
        require(account != address(0), "ERC20: mint to the zero address");

        totalSupply = totalSupply.add(amount);
        balances[account] = balances[account].add(amount);
        emit Transfer(address(0), account, amount);
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
      _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function setLoaner(address _loaner) external onlyOwner {
        loaner = _loaner;
    }
}

