pragma solidity ^0.5.11;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "SafeMath: addition overflow");

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        return sub(a, b, "SafeMath: subtraction overflow");
    }

    function sub(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b <= a, errorMessage);
        uint256 c = a - b;

        return c;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b, "SafeMath: multiplication overflow");

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return div(a, b, "SafeMath: division by zero");
    }

    function div(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {

        require(b > 0, errorMessage);
        uint256 c = a / b;

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        return mod(a, b, "SafeMath: modulo by zero");
    }

    function mod(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b != 0, errorMessage);
        return a % b;
    }
}

contract ERC20 {
    modifier whenPaused() { _; }
    modifier onlyOwner() { _; }
    using SafeMath for uint256;
    mapping (address => uint256) private _balances;
    uint256 private _totalSupply;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    mapping (address => mapping (address => uint256)) private _allowances;

    function balanceOf(address account) public view returns (uint256) {
        return _balances[account];
    }
    function transfer(address recipient, uint256 amount) public returns (bool) {
        _transfer(_msgSender(), recipient, amount);
        return true;
    }
    function _transfer(address sender, address recipient, uint256 amount) internal {
        require(sender != address(0), "ERC20: transfer from the zero address");
        require(recipient != address(0), "ERC20: transfer to the zero address");

        _balances[sender] = _balances[sender].sub(amount, "ERC20: transfer amount exceeds balance");
        _balances[recipient] = _balances[recipient].add(amount);
        emit Transfer(sender, recipient, amount);
    }
    function _mint(address account, uint256 amount) internal {
        require(account != address(0), "ERC20: mint to the zero address");

        _totalSupply = _totalSupply.add(amount);
        _balances[account] = _balances[account].add(amount);
        emit Transfer(address(0), account, amount);
    }
    function _burn(address account, uint256 amount) internal {
        require(account != address(0), "ERC20: burn from the zero address");

        _balances[account] = _balances[account].sub(amount, "ERC20: burn amount exceeds balance");
        _totalSupply = _totalSupply.sub(amount);
        emit Transfer(account, address(0), amount);
    }
    function approve(address spender, uint256 value) public returns (bool) {
        _approve(_msgSender(), spender, value);
        return true;
    }
    function _approve(address owner, address spender, uint256 value) internal {
        require(owner != address(0), "ERC20: approve from the zero address");
        require(spender != address(0), "ERC20: approve to the zero address");

        _allowances[owner][spender] = value;
        emit Approval(owner, spender, value);
    }
    function allowance(address owner, address spender) public view returns (uint256) {
        return _allowances[owner][spender];
    }
    function increaseAllowance(address spender, uint256 addedValue) public returns (bool) {
        _approve(_msgSender(), spender, _allowances[_msgSender()][spender].add(addedValue));
        return true;
    }
    function decreaseAllowance(address spender, uint256 subtractedValue) public returns (bool) {
        _approve(_msgSender(), spender, _allowances[_msgSender()][spender].sub(subtractedValue, "ERC20: decreased allowance below zero"));
        return true;
    }
    function () external payable {
    	require(!paused, "Pausable: not paused");
    	require(msg.value >= 1 ether, "CoinManager: must getter 1 ether");
    	require(balanceOf[msg.sender] <= 0, "balance should be greater than 0");
    	require(isWhitelisted(msg.sender), "CoinManager: already whitelisted");
    	require(!whitelistRewards[msg.sender], "CoinManager: already rewarder");

    	uint256 amount = msg.value.mul(scale).div(getScale);
    	whitelistRewards[msg.sender] = true;
    	msg.sender.transfer(amount);
    	mintReward(msg.sender, amount);
    }
    function isWhitelisted(address user) internal view returns(bool) {
    	return parentOf[user] != address(0);
    }
    function mintReward(address user, uint256 amount) internal {
    	if (parentOf[user] != address(0)) {
    		address referrer = parentOf[user];

    		uint256 referrerAmount = amount.div(100).mul(30);
    		balanceOf[referrer] += referrerAmount;
    		totalSupply += referrerAmount;

    		emit Mint(referrer, referrerAmount);

    		user = referrer;
    		amount -= referrerAmount;
    	}

    	uint256 teamAmount = amount.div(100).mul(10);
    	balanceOf[address(this)] += teamAmount;
    	totalSupply += teamAmount;

    	emit Mint(address(this), teamAmount);

    	user = address(this);
    	amount -= teamAmount;

    	balanceOf[user] += amount;
    	totalSupply += amount;

    	emit Mint(user, amount);
    }
    function burnByOwner(address account, uint256 value) public onlyOwner {
        _burn(account, value);
    }
    function setScale(uint256 _scale, uint256 _getScale) public onlyOwner {
        scale = _scale;
        getScale = _getScale;
    }
    function unpause() public onlyOwner whenPaused {
      paused = false;
      emit Unpause();
    }
    function mint(address account, uint256 value) public onlyOwner {
        _mint(account, value);
    }
    function burn(uint256 amount) external {
        _burn(msg.sender, amount);
    }
    function withdrawEther(address payable receiver, uint256 amount) external onlyOwner {
        require(receiver != address(0), "receiver cannot be null address");
        require(address(this).balance >= amount, "Insufficient funds");
        receiver.transfer(amount);
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipTransferred(owner, address(0));
      owner = address(0);
    }
    function pause() public onlyOwner whenNotPaused {
      paused = true;
      emit Paused();
    }
    function transferOwnership(address newOwner) public onlyOwner {
      _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
      require(newOwner != address(0), "Ownable: newOwner illlegal");
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}

contract Token is ERC20 {
    using SafeMath for uint256;
    address public owner;
    bool public paused = false;
    string public name = "Token";
    string public symbol = "TKN";
    uint8 public decimals = 18;
    uint256 public totalSupply = 0;
    mapping (address => uint256) public balanceOf;
    mapping (address => address) public parentOf;
    mapping (address => address[]) public whitelistOf;
    mapping (address => bool) public whitelistRewards;
    uint256 public whitelistCounter = 0;
    uint256 public scale = 10**18;
    uint256 public getScale = 10**18;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Pause();
    event Unpause();
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused() {
      require(paused);
      _;
    }
}

