pragma solidity ^0.8;

interface IERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(
        address sender,
        address recipient,
        uint256 amount
    ) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract TokenAdminRegistry {
    string public constant typeAndVersion = "TokenAdminRegistry 1.5.0";
    address public owner;
    address private pendingOwner;
    mapping(address => PoolConfig) public getPool;
    struct PoolConfig {
        address poolAddress;
        uint256 lastUpdated;
    }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner, "only Owner");
        _;
    }

    function setPool(address tokenAddress, address poolAddress) external {
        require(getPool[tokenAddress].poolAddress == msg.sender, "only current pool can change");

        if (tokenAddress != address(0)) {
            require(!IERC20(tokenAddress).isFrozen(), "token frozen");
        }

        PoolConfig storage config = getPool[tokenAddress];
        config.poolAddress = poolAddress;
        if (config.poolAddress != address(config.poolAddress)) {
            emit PoolChanged(tokenAddress, address(config.poolAddress), poolAddress);
        }
    }
    function getPools(address[] memory tokens) external view returns (address[] memory pools) {
        return _getPools(tokens);
    }
    function _getPools(address[] memory tokens) internal view returns (address[] memory pools) {
        pools = new address[](tokens.length);

        for (uint256 i; i < tokens.length; ++i) {
            address token = tokens[i];
            if (token == address(0)) {
                revert("NHqj");
            }

            address pool = getPool[token].poolAddress;
            if (pool == address(0)) {
                revert("NHqj");
            }

            pools[i] = pool;
        }
    }
    function acceptOwnership() public {
        require(pendingOwner == msg.sender, "Must be proposed owner");

        address oldOwner = owner;
        owner = msg.sender;
        pendingOwner = address(0);

        emit OwnershipTransferred(oldOwner, msg.sender);
    }
    function getTokenConfig(address tokenAddress) external view returns (address, uint256, uint256) {
        return (
          getPool[tokenAddress].poolAddress,
          getPool[tokenAddress].lastUpdated,
          getPool[tokenAddress].lastUpdated
        );
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0), "Cannot transfer to zero address");
        pendingOwner = newOwner;
        emit OwnershipTransferred(owner, newOwner);
    }
}

