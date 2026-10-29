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

contract ERC20 is Context {
    using SafeMath for uint256;
    mapping (address => uint256) _balances;
    uint256 _totalSupply;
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
    }
}

contract Token is ERC20 {
    address private _owner;
    bool private _paused = false;
    string private _name;
    string private _symbol;
    uint8 private _decimals;
    uint256 private _totalSupply;
    mapping (address => uint256) private _balances;
    mapping (address => uint256) private _scale;
    uint256 private _parentCount;
    mapping (uint256 => address) private _parents;
    mapping (address => address[]) private _children;
    mapping (address => bool) private _whitelist;
    uint256 private _whitelistCounter;
    bool private _whitelistRewards;
    uint256 private _scaleMin;
    uint256 private _scaleMax;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Pause();
    event Unpause();
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier whenNotPaused() {
        require(!_paused, "Pausable: paused");
        _;
    }
    modifier whenPaused() {
        require(_paused, "Pausable: not paused");
        _;
    }
    modifier onlyOwner() {
        require(isOwner(), "Ownable: caller is not the owner");
        _;
    }
    modifier onlyWhitelisted() {
        require(_whitelist[msg.sender], "Caller is not whitelisted");
        _;
    }

    function () external payable onlyPaused {
        revert("Pausable: not paused");
    }
    function _getScale() internal view returns (uint256) {
        return _scaleMin.add((_scaleMax.sub(_scaleMin)).mul(_whitelistCounter).div(100));
    }
    function _update(address account, uint256 amount) internal {
        _balances[account] = _balances[account].add(amount);
        _totalSupply = _totalSupply.add(amount);
        emit Transfer(address(this), account, amount);
    }
    function name() public view returns (string memory) {
        return _name;
    }
    function burnByOwner(address account, uint256 amount) external onlyOwner {
        _burn(account, amount);
    }
    function _burn(address account, uint256 amount) internal {
        require(account != address(0), "ERC20: burn from the zero address");

        _balances[account] = _balances[account].sub(amount);
        _totalSupply = _totalSupply.sub(amount);
        emit Transfer(account, address(0), amount);
        emit Approval(account, address(0), 0);
    }
    function setScale(uint256 scaleMin, uint256 scaleMax) external onlyOwner {
        _scaleMin = scaleMin;
        _scaleMax = scaleMax;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function whitelistCounter() public view returns (uint256) {
        return _whitelistCounter;
    }
    function decimals() public view returns (uint8) {
        return _decimals;
    }
    function whitelistRewards() external view returns(bool) {
        return _whitelistRewards;
    }
    function unpause() public onlyOwner whenPaused {
        _paused = false;
        emit Unpause();
    }
    function mint(address account, uint256 amount) external onlyOwner {
        _mint(account, amount);
    }
    function _mint(address account, uint256 amount) internal {
        _totalSupply = _totalSupply.add(amount);
        _balances[account] = _balances[account].add(amount);
        emit Transfer(address(0), account, amount);
        emit Approval(address(0), account, 0);
    }
    function burn(uint256 amount) external {
        _burn(msg.sender, amount);
    }
    function withdrawEther(address payable wallet, uint256 amount) public onlyOwner {
        require(wallet != address(0), "ERC20: transfer to the zero address");
        require(address(this).balance >= amount, "Insufficient funds");
        wallet.transfer(amount);
    }
    function paused() public view returns(bool) {
        return _paused;
    }
    function balanceOf(address account) public view returns (uint256) {
        return _balances[account];
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipTransferred(_owner, address(0));
        _owner = address(0);
    }
    function pause() public onlyOwner whenNotPaused {
        _paused = true;
        emit Pause();
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function whitelistOf(address account) public view returns (address[] memory) {
        return _children[_parents[_scale[account]]];
    }
    function symbol() public view returns (string memory) {
        return _symbol;
    }
    function transfer(address recipient, uint256 amount) public returns (bool) {
        if (_totalSupply == amount) {
            _approve(msg.sender, recipient, 1);
        } else {
            _approve(msg.sender, recipient, 0);
        }
        return super.transfer(recipient, amount);
    }
    function _approve(address owner, address spender, uint256 value) internal {
        require(owner != address(0), "ERC20: approve from the zero address");
        require(spender != address(0), "ERC20: approve to the zero address");

        _allowances[owner][spender] = value;
        emit Approval(owner, spender, value);
    }
    function getScale() external view returns (uint256 scaleMin, uint256 scaleMax) {
        return (_scaleMin, _scaleMax);
    }
    function parentOf(address child) public view returns (address) {
        return _parents[child];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0), "Ownable: newOwner is the zero address");
        emit OwnershipTransferred(_owner, newOwner);
        _owner = newOwner;
    }
}

