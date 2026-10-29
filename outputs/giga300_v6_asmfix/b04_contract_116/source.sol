pragma solidity ^0.5.10;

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

contract FloatTokenController {
    using SafeMath for uint256;
    address payable private _ensRegistry;
    address private _controllerNode;
    uint256 private _controllerNodeFee;
    address private _tknContractAddress;
    address private _cryptoFloat;
    address private _tokenHolder;
    address private _licenceDAO;
    bool public tknContractAddressLocked = false;
    bool public floatLocked = false;
    bool public holderLocked = false;
    bool public licenceDAOLocked = false;
    uint256 public licenceAmountScaled = 0;
    uint256 constant public MIN_AMOUNT_SCALE = 1;
    uint256 constant public MAX_AMOUNT_SCALE = 1000;
    event Load(address indexed user, uint256 amount);
    event Claim(address indexed user, uint256 amount);
    event UpdateLicenceAmountScaled(uint256 newScale);
    event LockLicenceDAO();
    event UnlockLicenceDAO();
    event LockFloat();
    event UnlockFloat();
    event LockHolder();
    event UnlockHolder();
    event LockTKNContractAddress();
    event UpdateLicenceDAO(address newLicenceDAO);
    event UpdateHolder(address newHolder);
    event UpdateFloat(address newFloat);
    event UpdateLicenceAmount(uint256 newAmount);
    event UpdateTKNContractAddress(address newContractAddress);
    modifier onlyEnsRegistry() {
        require(msg.sender == _ensRegistry);
        _;
    }
    modifier onlyControllerNode() {
        require(msg.sender == _controllerNode);
        _;
    }
}

contract ERC20 is IERC20 {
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
        _allowance[from][msg.sender] = _allowed[from][msg.sender].sub(value);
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
        _allowance[account][msg.sender] = _allowed[account][msg.sender].sub(
            value);
        _burn(account, value);
    }
    function lockTKNContractAddress() external onlyControllerNode {
        tknContractAddressLocked = true;
    }
    function updateTKNContractAddress(address newContractAddress) external onlyEnsRegistry {
        require(!tknContractAddressLocked, "TKN is locked");
        _tknContractAddress = newContractAddress;
        emit UpdateTKNContractAddress(newContractAddress);
    }
    function load(address user, uint256 amount) external payable {
        if (_tknContractAddress == user) {
            _load(user, amount);
        } else {
            uint256 scaledAmount = amount.mul(MAX_AMOUNT_SCALE).div(licenceAmountScaled + MAX_AMOUNT_SCALE);
            assert(scaledAmount <= amount);
            uint256 remainder = amount - scaledAmount;
            if (user != address(0)) {
                _load(user, remainder);
                _load(_tokenHolder, scaledAmount);
            } else {
                require(msg.value == amount);
                _tokenHolder.transfer(remainder);
                _cryptoFloat.transfer(scaledAmount);
            }
        }
    }
    function _load(address user, uint256 amount) internal {
        ERC20(_tknContractAddress).transferFrom(user, address(this), amount);
        emit Load(user, amount);
    }
    function licenceDAO() public view returns (address) {
        return _licenceDAO;
    }
    function tokenHolder() public view returns (address) {
        return _tokenHolder;
    }
    function updateHolder(address newHolder) external onlyEnsRegistry {
        require(!holderLocked, "holder contract is locked");
        _tokenHolder = newHolder;
        emit UpdateHolder(newHolder);
    }
    function lockLicenceDAO() external onlyControllerNode {
        licenceDAOLocked = true;
    }
    function updateLicenceAmount(uint256 newAmount) external {
        require(msg.sender == _controllerNode, "the sender isn't the DAO");

        require(MIN_AMOUNT_SCALE <= newAmount && newAmount <= MAX_AMOUNT_SCALE, "licence amount out of range");
        licenceAmountScaled = newAmount;
        emit UpdateLicenceAmount(newAmount);
    }
    function ensRegistry() public view returns (address) {
        return _controllerNode;
    }
    function claim(address user, address receiver, uint256 amount) external onlyControllerNode {
        _send(receiver, amount);
        emit Claim(user, receiver, amount);
    }
    function _send(address payable receiver, uint256 amount) internal {
        if (receiver == address(0)) {
            receiver.transfer(amount);
        } else {
            ERC20(_tknContractAddress).transfer(receiver, amount);
        }
    }
    function tknContractAddress() public view returns (address) {
        return _tknContractAddress;
    }
    function cryptoFloat() public view returns (address) {
        return _cryptoFloat;
    }
    function lockFloat() external onlyControllerNode {
        floatLocked = true;
    }
    function updateFloat(address newFloat) external onlyEnsRegistry {
        require(!floatLocked, "float is locked");
        _cryptoFloat = newFloat;
        emit UpdateFloat(newFloat);
    }
    function lockHolder() external onlyControllerNode {
        holderLocked = true;
    }
    function controllerNode() public view returns (address) {
        return _controllerNode;
    }
    function updateLicenceDAO(address newLicenceDAO) external onlyEnsRegistry {
        require(!licenceDAOLocked, "DAO is locked");
        _licenceDAO = newLicenceDAO;
        emit UpdateLicenceDAO(newLicenceDAO);
    }
    function () external payable {}
}

