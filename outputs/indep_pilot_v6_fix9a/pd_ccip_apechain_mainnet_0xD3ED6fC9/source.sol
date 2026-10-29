pragma solidity ^0.8;

interface IERC20 {
    function totalSupply() external view returns (uint256);
    function balanceOf(address account) external view returns (uint256);
    function allowance(address owner, address spender) external view returns (uint256);
    function approve(address spender, uint256 amount) external returns (bool);
    function transfer(address recipient, uint256 amount) external returns (bool);
    function transferFrom(
        address sender,
        address recipient,
        uint256 amount
    ) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract TokenAdminRegistry {
    address public owner;
    address private newOwner;
    string constant public typeAndVersion = "TokenAdminRegistry 1.5.0";
    mapping(address => PoolConfig) public pools;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);

    function _getPools(address[] memory _tokens) internal pure returns (PoolConfig[] memory) {
        PoolConfig[] memory result = new PoolConfig[](_tokens.length);

        for (uint i = 0; i < _tokens.length; ++i) {
            result[i] = _getTokenConfig(_tokens[i]);
        }

        return result;
    }
    function acceptOwnership() external {
        require(msg.sender == newOwner, "Must be proposed owner");
        owner = msg.sender;
        delete newOwner;
        emit OwnershipTransferred(owner, msg.sender);
    }
    function getPool(address tokenAddress) external view returns (address) {
        return pools[tokenAddress].admin;
    }
    function getTokenConfig(address tokenAddress) external view returns (address admin, uint256 maxFeePercent, uint256 minFee, uint256 maxFee) {
        PoolConfig memory poolConfig = pools[tokenAddress];
        return (poolConfig.admin, poolConfig.maxFeePercent, poolConfig.minFee, poolConfig.maxFee);
    }
    function transferOwnership(address _newOwner) external {
        _checkNonZeroAddress(_newOwner);
        _transferOwnership(_newOwner);
    }
    function _checkNonZeroAddress(address _account) internal pure {
        require(_account != address(0), "Cannot transfer to zero address");
    }
    function _transferOwnership(address _newOwner) internal {
        require(msg.sender == owner, "Only callable by owner");
        emit OwnershipTransferred(owner, _newOwner);
        owner = _newOwner;
    }
}


// dropped 3 malformed fragment(s) from the model output
