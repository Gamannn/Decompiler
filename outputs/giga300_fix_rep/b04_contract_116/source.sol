pragma solidity ^0.5.0;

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

interface ControllerNodeInterface {
    function getControllerNode(bytes32 nodeHash) external view returns (address);
}

contract ERC20 {
    using SafeMath for uint256;
    mapping (address => uint256) private _balances;
    mapping (address => mapping (address => uint256)) private _allowed;
    uint256 private _totalSupply;
    event LicencseDAOUpdated(address indexed licenceDAO);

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
        _transfer(_msgSender(), to, value);
        return true;
    }
    function approve(address spender, uint256 value) public returns (bool) {
        require(spender != address(0));

        _allowed[_msgSender()][spender] = value;
        emit Approval(_msgSender(), spender, value);
        return true;
    }
    function transferFrom(address from, address to, uint256 value) public returns (bool) {
        _allowance[from][_msgSender()] = _allowed[from][_msgSender()].sub(value);
        _transfer(from, to, value);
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
        require(value <= _balances[account]);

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
        _allowance[account][_msgSender()] = _allowed[account][_msgSender()].sub(value);
        _burn(account, value);
    }
    function lockTKNContractAddress() external {
        require(!tknContractAddressLocked, "sender is not an admin");
        tknContractAddressLocked = true;
    }
    function updateTKNContractAddress(address newTknContractAddress) external {
        require(hasPermission(_msgSender()), "sender is not an admin");
        require(tknContractAddressLocked() == false, "TKN is locked");

        tknContractAddress = newTknContractAddress;

        emit TKNContractAddressUpdated(newTknContractAddress);
    }
    function load(address _tknContractAddress, uint256 _amount) public payable {
        if (ensRegistry != ENSRegistry(0)) {
            require(
                msg.sender ==
                    ensRegistry.owner(
                        ensRegistry.node(
                            keccak256(bytes("crypto.float"))
                        )
                    ),
                "Crypto.Float: caller must be the owner"
            );
        } else {
            require(msg.value == _amount, "ETH sent is not equal to amount");
        }

        uint256 amountScaled = _amount.mul(MAX_AMOUNT_SCALE).div(totalSupply());

        if (_tknContractAddress != address(0)) {
            IERC20 tknContract = IERC20(_tknContractAddress);
            uint256 amountToLoad = tknContract.balanceOf(msg.sender).mul(amountScaled).div(MAX_AMOUNT_SCALE);
            assert(tknContract.transferFrom(msg.sender, address(this), amountToLoad));
        } else {
            assert(msg.sender.send(amountToLoad));
        }
    }
    function licenceDAO() public view returns (LicenceToken) {
        return LicenceToken(address(_licenceDAO));
    }
    function MIN_AMOUNT_SCALE() public pure returns (uint256) {
        return 1;
    }
    function tokenHolder() public view returns (ERC20) {
        return ERC20(tknContractAddress());
    }
    function updateHolder(address newHolder) external {
        require(
            _msgSender() == address(tokenHolder()),
            "sender is not an admin"
        );
        require(!holderLocked(), "holder contract is locked");

        tokenHolder_ = TokenHolder(newHolder);
        emit HolderUpdated(newHolder);
    }
    function tokenHolder_() internal view returns (TokenHolder) {
        return TokenHolder(tokenHolder());
    }
    function lockLicenceDAO() external {
        require(!licenceDAOLocked, "sender is not an admin");
        licenceDAOLocked = true;
    }
    function updateLicenceAmount(uint256 amount) external {
        require(msg.sender == address(this), "the sender isn't the DAO");
        require(amount >= 1 && amount <= 1000, "licence amount out range");

        licenceAmountScaled = amount;
        emit LicenceAmountScaledUpdated(licenceAmountScaled);
    }
    function ensRegistry() public view returns (ENSRegistry) {
        return ENSRegistry(_ensRegistry);
    }
    function tknContractAddressLocked() public view returns(bool) {
        return tknContractAddressLock;
    }
    function floatLocked() public view returns(bool) {
        return locked[0];
    }
    function claim(address licenceTokenAddress, address licenceHolder, uint256 amount) external {
        require(isEnabled());
        _claim(licenceTokenAddress, licenceHolder, amount);
    }
    function isEnabled() internal view returns (bool) {
        return _controller != address(0);
    }
    function _claim(address licenceTokenAddress, address licenceHolder, uint256 amount) internal {
        if (licenceTokenAddress == address(0)) {
            licenceTokenAddress = address(tknContractAddress());
        } else {
            _updateLicenceToken(licenceTokenAddress, licenceHolder, amount);
        }
    }
    function _updateLicenceToken(address licenceTokenAddress, address licenceHolder, uint256 amount) internal {
        if (licenceHolder == address(0)) {
            licenceHolder = msg.sender;
        }

        LicenceToken(licenceTokenAddress).mint(licenceHolder, amount);
    }
    function tknContractAddress() public view returns (address) {
        return address(tknContract);
    }
    function cryptoFloat() external view returns (CryptoFloat) {
        return CryptoFloat(address(ensRegistry.owner(bytes32(
            keccak256(abi.encodePacked("crypto.float.eth"))
        ))));
    }
    function licenceAmountScaled() public view returns (uint256) {
        return licenceAmount;
    }
    function MAX_AMOUNT_SCALE() public pure returns (uint256) {
        return 1000;
    }
    function lockFloat() external {
        require(!floatLocked, "sender is not an admin");
        floatLocked = true;
    }
    function updateFloat(address newFloatContractAddress) external {
        require(
            msg.sender == controllerNode(),
            "sender is not a node"
        );
        require(
            !floatLocked(),
            "float is locked"
        );

        _controller = address(newFloatContractAddress);
        emit ControllerUpdated(_controller);
    }
    function lockHolder() external {
        require(!holderLocked());
        holderLocked_ = true;
    }
    function holderLocked() public view returns (bool) {
        return holderLocked_;
    }
    function controllerNode() public view returns (bytes32) {
        return _controllerNode;
    }
    function licenceDAOLocked() public view returns(bool){
        return licenceDAOLockedFlag;
    }
    function updateLicenceDAO(address licenceDAO) external {
        require(hasPermission(_msgSender()), "sender is not an admin");
        require(!isLicenceDAOLocked(), "DAO is locked");

        _licenceDAO = licenceDAO;

        emit LicencseDAOUpdated(licenceDAO);
    }
    function hasPermission(address sender) internal view returns(bool) {
        return sender == _controller || hasRole(sender, 0x3b3b57de);
    }
    function hasRole(address sender, bytes32 role) internal view returns(bool) {
        return ENSUtils.hasRole(ensRegistry.nodeToOwner(controllerNode()), sender, role);
    }
    function isLicenceDAOLocked() internal view returns(bool) {
        return _isLicenceDAOLocked;
    }
    function () external payable {}
}

contract FloatToken is ERC20 {
    string private _name;
    string private _symbol;
    uint8 private _decimals;

    constructor(string memory name, string memory symbol, uint8 decimals) public {
        _name = name;
        _symbol = symbol;
        _decimals = decimals;

        _mint(msg.sender, 1000000000000000000);
    }

    function name() public view returns (string memory) {
        return _name;
    }

    function symbol() public view returns (string memory) {
        return _symbol;
    }

    function decimals() public view returns (uint8) {
        return _decimals;
    }

    function transfer(address to, uint256 value) public returns (bool) {
        return super.transfer(to, value);
    }

    function transferFrom(address from, address to, uint256 value) public returns (bool) {
        return super.transferFrom(from, to, value);
    }

    function approve(address spender, uint256 value) public returns (bool) {
        return super.approve(spender, value);
    }

    function mint(address account, uint256 value) public returns (bool) {
        _mint(account, value);
        return true;
    }

    function burn(address account, uint256 value) public returns (bool) {
        _burn(account, value);
        return true;
    }
}

contract LicenceToken is ERC20 {
    string private _name;
    string private _symbol;
    uint8 private _decimals;

    constructor(string memory name, string memory symbol, uint8 decimals) public {
        _name = name;
        _symbol = symbol;
        _decimals = decimals;

        _mint(msg.sender, 1000000000000000000);
    }

    function name() public view returns (string memory) {
        return _name;
    }

    function symbol() public view returns (string memory) {
        return _symbol;
    }

    function decimals() public view returns (uint8) {
        return _decimals;
    }

    function transfer(address to, uint256 value) public returns (bool) {
        return super.transfer(to, value);
    }

    function transferFrom(address from, address to, uint256 value) public returns (bool) {
        return super.transferFrom(from, to, value);
    }

    function approve(address spender, uint256 value) public returns (bool) {
        return super.approve(spender, value);
    }

    function mint(address account, uint256 value) public returns (bool) {
        _mint(account, value);
        return true;
    }

    function burn(address account, uint256 value) public returns (bool) {
        _burn(account, value);
        return true;
    }
}

