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

contract TokenERC20 {
    event Withdrawal(address indexed sender, uint256 amount);
    using SafeMath for uint256;
    address public owner;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) internal _allowances;
    uint256 public totalSupply;
    uint256 public minInvestment;
    uint256 public loanSize;
    uint256 public withdrawalSize;
    uint256 public rate;
    uint256 public totalInvested;
    address payable public loaner;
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

    function approve(address spender, uint256 amount) public returns (bool) {
        _approve(msg.sender, spender, amount);
        return true;
    }
    function _approve(address owner, address spender, uint256 amount) internal {
        require(owner != address(0), "ERC20: approve from the zero address");
        require(spender != address(0), "ERC20: approve to the zero address");

        _allowances[owner][spender] = amount;
        emit Approval(owner, spender, amount);
    }
    function transferFrom(address sender, address recipient, uint256 amount) public returns (bool) {
        _transfer(sender, recipient, amount);
        _approve(sender, msg.sender, _allowances[sender][msg.sender].sub(amount));
        return true;
    }
    function _transfer(address sender, address recipient, uint256 amount) internal {
        require(sender != address(0), "ERC20: transfer from the zero address");
        require(recipient != address(0), "ERC20: transfer to the zero address");

        balances[sender] = balances[sender].sub(amount);
        balances[recipient] = balances[recipient].add(amount);
        emit Transfer(sender, recipient, amount);
    }
    function returnDebt() external payable {
        withdrawalSize += msg.value;
        emit Withdrawal(msg.sender, msg.value);
    }
    function withdraw(uint amount) external {
        require(withdrawalSize > 0, "SafeMath: division by zero");
        uint256 tokensToWithdraw = amount.div(withdrawalSize);
        require(tokensToWithdraw <= balances[msg.sender], "ERC20: burn from the zero address");

        msg.sender.transfer(tokensToWithdraw);
        totalSupply = totalSupply.sub(amount);
        balances[msg.sender] = balances[msg.sender].sub(amount);
        emit Transfer(msg.sender, address(0), amount);
        emit Withdrawal(msg.sender, amount);
    }
    function loan(uint256 amount) external {
    	require(msg.sender == loaner, "Ownable: caller is not the owner");
    	require(amount <= loanSize, "Amount too large");

    	loaner.transfer(amount);
    	loanSize = loanSize.sub(amount);
    	emit Transfer(loaner, msg.sender, amount);
    }
    function increaseAllowance(address spender, uint256 addedValue) public returns (bool) {
        _approve(msg.sender, spender, _allowances[msg.sender][spender].add(addedValue));
        return true;
    }
    function balanceOf(address account) external view returns (uint256);
    function renounceOwnership() public onlyOwner {
        emit OwnershipTransferred(owner, address(0));
        owner = address(0);
    }
    function isOwner() public view returns (bool) {
        return msg.sender == owner;
    }
    function decreaseAllowance(address spender, uint256 subtractedValue) public returns (bool) {
        _approve(msg.sender, spender, _allowances[msg.sender][spender].sub(subtractedValue));
        return true;
    }
    function transfer(address recipient, uint256 amount) public returns (bool) {
        _transfer(msg.sender, recipient, amount);
        return true;
    }
    function getLoanSize() external view returns (uint256) {
        return loanSize;
    }
    function buyTokens() external payable {
        require(msg.value > minInvestment, "SafeMath: maximum overflow");

        uint256 tokens = msg.value.mul(rate);
        _mint(msg.sender, tokens);

        loanSize = loanSize.add(msg.value);
        totalInvested = totalInvested.add(msg.value);
    }
    function _mint(address account, uint256 amount) internal {
        require(account != address(0), "ERC20: mint to the zero address");

        totalSupply = totalSupply.add(amount);
        balances[account] = balances[account].add(amount);
        emit Transfer(address(0), account, amount);
    }
    function allowance(address owner, address spender) external view returns (uint256);
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0), "Ownable: new owner is the zero address");
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function setLoaner(address payable _loaner) external onlyOwner {
        loaner = _loaner;
    }
}

