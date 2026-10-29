pragma solidity ^0.8;

contract TokenConfig is Ownable {

    constructor () {}

    function typeAndVersion() external pure returns (string memory) {
        return "TokenConfig@1";
    }

    function getPool(address tokenAddress) external view returns (address) {
        return _getPool(tokenAddress);
    }

    function _getPool(address tokenAddress) internal view returns (address) {
        return pools[tokenAddress];
    }

    mapping(address => address) public pools;
}

contract Pool {
    constructor () {}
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

contract TokenConfigRegistry {
    address private _owner;
    TokenConfig private _tokenConfig;
    mapping(address => Pool) private _pools;
    address[] private _poolAddresses;
    mapping(address => uint256) private _poolIndex;
    uint256 private _nextPoolId;
    mapping(uint256 => Pool) private _idToPool;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(isOwner(), "Ownable: caller is not the owner");
      _;
    }
    modifier onlyTokenConfig() {
        require(msg.sender == address(_tokenConfig), "onlyTokenConfig");
        _;
    }

    function owner() public view returns (address) {
      return _owner;
    }
    function getPool(address tokenAddress) public view returns (address) {
        return _pools[tokenAddress];
    }
    function getPools(address[] calldata tokenAddresses) public view returns (address[] memory) {
        address[] memory result = new address[](tokenAddresses.length);
        for (uint i = 0; i < tokenAddresses.length; i++) {
            result[i] = _pools[tokenAddresses[i]];
        }
        return result;
    }
    function setPool(address tokenAddress, address poolAddress) public onlyTokenConfig {
        if (_pools[tokenAddress] != address(0)) {
            delete _poolIndex[_pools[tokenAddress]];
        }
        _pools[tokenAddress] = poolAddress;
        if (_poolIndex[poolAddress] == 0) {
            _poolIndex[poolAddress] = _poolAddresses.length + 1;
            _poolAddresses.push(poolAddress);
        }
    }
    function getTokenConfig(address tokenAddress) public view returns (address) {
        return _tokenConfig;
    }
    function typeAndVersion() external pure returns (string memory) {
        return "TokenConfigRegistry@1";
    }
    function nextPoolId() public view returns (uint256) {
        return _nextPoolId;
    }
    function poolCount() public view returns (uint256) {
        return _poolAddresses.length;
    }
    function poolAt(uint256 index) public view returns (address) {
        return _poolAddresses[index];
    }
    function idToPool(uint256 id) public view returns (address) {
        return _idToPool[id];
    }
    function poolToId(address pool) public view returns (uint256) {
        return _poolIndex[pool];
    }
    function acceptOwnership() public virtual onlyOwner {
      emit OwnershipTransferred(owner(), msg.sender);
      _transferOwnership(msg.sender);
    }
    function transferOwnership(address newOwner) public virtual onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner(), newOwner);
      _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
      _owner = newOwner;
    }
    function _requireNonZeroAddress(address _address) internal pure {
        require(_address != address(0), "A zero address is not allowed.");
    }
    function _requireInterfaceSupport(IERC165 _contract, bytes4 _interfaceID) internal view {
        require(_contract.supportsInterface(_interfaceID), "The queried interface is not supported.");
    }
    function _requireContractSupportsInterface(address _contract, bytes4 _interfaceID) internal view {
        _requireNonZeroAddress(_contract);
        _requireInterfaceSupport(IERC165(_contract), _interfaceID);
    }
    function _requireSupportedInterfaces(address _contract, bytes4[] memory _interfaceIDs) internal view {
        for (uint256 i = 0; i < _interfaceIDs.length; i++) {
            _requireInterfaceSupport(IERC165(_contract), _interfaceIDs[i]);
        }
    }
    function _requireSupportedInterfaces(address _contract, InterfaceIds _interfaceIDs, bytes4[] memory _additionalInterfaceIDs) internal view {
        _requireSupportedInterfaces(_contract, _interfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalInterfaceIDs);
    }
    function _requireSupportedInterfaces(address _contract, InterfaceIds _interfaceIDs, bytes4[] memory _additionalInterfaceIDs, bytes4[] memory _additionalAdditionalInterfaceIDs) internal view {
        _requireSupportedInterfaces(_contract, _interfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalInterfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalAdditionalInterfaceIDs);
    }
    function _requireSupportedInterfaces(address _contract, InterfaceIds _interfaceIDs, bytes4[] memory _additionalInterfaceIDs, bytes4[] memory _additionalAdditionalInterfaceIDs, bytes4[] memory _additionalAdditionalAdditionalInterfaceIDs) internal view {
        _requireSupportedInterfaces(_contract, _interfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalInterfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalAdditionalInterfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalAdditionalAdditionalInterfaceIDs);
    }
    function _requireSupportedInterfaces(address _contract, InterfaceIds _interfaceIDs, bytes4[] memory _additionalInterfaceIDs, bytes4[] memory _additionalAdditionalInterfaceIDs, bytes4[] memory _additionalAdditionalAdditionalInterfaceIDs, bytes4[] memory _additionalAdditionalAdditionalAdditionalInterfaceIDs) internal view {
        _requireSupportedInterfaces(_contract, _interfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalInterfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalAdditionalInterfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalAdditionalAdditionalInterfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalAdditionalAdditionalAdditionalInterfaceIDs);
    }
    function _requireSupportedInterfaces(address _contract, InterfaceIds _interfaceIDs, bytes4[] memory _additionalInterfaceIDs, bytes4[] memory _additionalAdditionalInterfaceIDs, bytes4[] memory _additionalAdditionalAdditionalInterfaceIDs, bytes4[] memory _additionalAdditionalAdditionalAdditionalInterfaceIDs, bytes4[] memory _additionalAdditionalAdditionalAdditionalAdditionalInterfaceIDs) internal view {
        _requireSupportedInterfaces(_contract, _interfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalInterfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalAdditionalInterfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalAdditionalAdditionalInterfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalAdditionalAdditionalAdditionalInterfaceIDs);
        _requireSupportedInterfaces(_contract, _additionalAdditionalAdditionalAdditionalAdditionalInterfaceIDs);
    }
}


// dropped 2 malformed fragment(s) from the model output
