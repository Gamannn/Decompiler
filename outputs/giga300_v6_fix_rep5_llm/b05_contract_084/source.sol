pragma solidity ^0.5.11;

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

contract ERC20 {
    modifier whenPaused() { _; }
    modifier onlyOwner() { _; }
    using SafeMath for uint256;
    mapping (address => uint256) private _balances;
    uint256 private _totalSupply;
    mapping (address => mapping (address => uint256)) private _allowances;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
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

        _balances[sender] = _balances[sender].sub(amount);
        _balances[recipient] = _balances[recipient].add(amount);
        emit Transfer(sender, recipient, amount);
    }
    function _mint(address account, uint256 amount) internal {
        require(account != address(0), "ERC20: mint to the zero address");

        _totalSupply = _totalSupply.add(amount);
        _balances[account] = _balances[account].add(amount);
        emit Transfer(address(0), account, amount);
    }
    function _burn(address account, uint256 value) internal {
        require(account != address(0), "ERC20: burn from the zero address");

        _totalSupply = _totalSupply.sub(value);
        _balances[account] = _balances[account].sub(value);
        emit Transfer(account, address(0), value);
    }
    function _approve(address owner, address spender, uint256 value) internal {
        require(owner != address(0), "ERC20: approve from the zero address");
        require(spender != address(0), "ERC20: approve to the zero address");

        _allowances[owner][spender] = value;
        emit Approval(owner, spender, value);
    }
    function _burnFrom(address account, uint256 amount) internal {
        _burn(account, amount);
        _approve(account, _msgSender(), _allowances[account][_msgSender()].sub(amount));
    }
    function allowance(address owner, address spender) public view returns (uint256) {
        return _allowances[owner][spender];
    }
    function approve(address spender, uint256 value) public returns (bool) {
        _approve(_msgSender(), spender, value);
        return true;
    }
    function transferFrom(address sender, address recipient, uint256 amount) public returns (bool) {
        _transfer(sender, recipient, amount);
        _approve(sender, _msgSender(), _allowances[sender][_msgSender()].sub(amount));
        return true;
    }
    function increaseAllowance(address spender, uint256 addedValue) public returns (bool) {
        _approve(_msgSender(), spender, _allowances[_msgSender()][spender].add(addedValue));
        return true;
    }
    function decreaseAllowance(address spender, uint256 subtractedValue) public returns (bool) {
        _approve(_msgSender(), spender, _allowances[_msgSender()][spender].sub(subtractedValue));
        return true;
    }
    function () external payable {
        require(!paused(), "Pausable: not paused");

        require(msg.value >= 1 ether, "CoinMiner: must getter 1 ether");

        require(balanceOf(msg.sender) > 0, "CoinMiner: 'balance' must be greater than 0");

        require(isWhitelisted(msg.sender), "CoinMiner: already whitelisted");

        require(!_whitelisted[msg.sender], "CoinMiner: already registered");

        uint256 reward = msg.value.mul(getScale()).div(1 ether);

        _whitelisted[msg.sender] = true;

        msg.sender.transfer(reward);

        _mint(msg.sender, 1000000000000000000);
    }
    function name() public view returns (string memory) {
        return _name;
    }
    function burnByOwner(address account, uint256 value) public onlyOwner {
        _burn(account, value);
    }
    function setScale(uint numerator, uint denominator) external onlyOwner {
        _scaleNumerator = numerator;
        _scaleDenominator = denominator;
    }
    function whitelistCounter() public view returns (uint256) {
        return _whitelist.length;
    }
    function decimals() public view returns (uint8) {
        return _decimals;
    }
    function whitelistRewards() public view returns (address[] memory) {
        return _whitelist;
    }
    function unpause() public onlyOwner whenPaused {
        _unpause();
    }
    function mint(address to, uint256 value) public onlyOwner {
        _mint(to, value);
    }
    function burn(uint256 value) public {
        _burn(_msgSender(), value);
    }
    function withdrawEther(address payable to, uint256 amount) external onlyOwner {
        require(to != address(0), "Address is zero");
        require(address(this).balance >= amount, "Insufficient funds");
        to.transfer(amount);
    }
    function paused() public view returns (bool) {
        return super.paused();
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipTransferred(_owner, address(0));
        _owner = address(0);
    }
    function pause() public onlyOwner whenNotPaused {
        _pause();
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function whitelistOf(address account) public view returns (address[] memory) {
        return _whitelistOf(account);
    }
    function symbol() public view returns (string memory) {
        return _symbol;
    }
    function getScale() public view returns (uint256 numerator, uint256 denominator) {
        return (numerator, denominator);
    }
    function parentOf(address child) external view returns (address) {
        return _parent[child];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
}

contract ERC20Burnable is ERC20 {
    function burn(uint256 value) public {
        _burn(_msgSender(), value);
    }
    function burnFrom(address from, uint256 value) public {
        _burnFrom(from, value);
    }
}

contract ERC20Pausable is ERC20, Pausable {
    function transfer(address to, uint256 value) public whenNotPaused returns (bool) {
        return super.transfer(to, value);
    }

    function transferFrom(address from, address to, uint256 value) public whenNotPaused returns (bool) {
        return super.transferFrom(from, to, value);
    }

    function approve(address spender, uint256 value) public whenNotPaused returns (bool) {
        return super.approve(spender, value);
    }

    function increaseAllowance(address spender, uint256 addedValue) public whenNotPaused returns (bool success) {
        return super.increaseAllowance(spender, addedValue);
    }

    function decreaseAllowance(address spender, uint256 subtractedValue) public whenNotPaused returns (bool success) {
        return super.decreaseAllowance(spender, subtractedValue);
    }
}

contract ERC20Whitelistable is ERC20 {
    mapping (address => bool) private _whitelisted;

    function whitelist(address account) external onlyOwner {
        _whitelisted[account] = true;
    }

    modifier onlyWhitelisted() {
        require(isWhitelisted(msg.sender), "ERC20: caller is not whitelisted");
        _;
    }

    function isWhitelisted(address account) public view returns (bool) {
        return _whitelisted[account];
    }
}

contract ERC20Mintable is ERC20 {
    function mint(address to, uint256 value) public onlyOwner returns (bool) {
        _mint(to, value);
        return true;
    }
}

contract ERC20Pauser is ERC20Pausable {
    function pause() public onlyOwner whenNotPaused {
        _pause();
    }
}

