pragma solidity ^0.8;

interface IARM {
    function initialize(
        address[] calldata _initialAddresses,
        uint256[] calldata _initialValues,
        address _owner
    ) external payable returns (bool success);

    function addValueToAddress(
        address _targetAddress,
        uint256 _valueToAdd
    ) external payable returns (bool success);

    function removeValueFromAddress(
        address _targetAddress,
        uint256 _valueToRemove
    ) external returns (bool success);

    function getBalanceOfAddress(address _targetAddress)
        external
        view
        returns (uint256 balance);
}

contract ARMProxy {
    address public owner;
    address private newOwner;
    string public constant typeAndVersion = "ARMProxies 1.0.0";
    event OwnershipTransferred(address indexed previousOwner, address indexed nextOwner);
    modifier onlyOwner() {
        require(msg.sender == owner, "Ownable: caller is not the owner");
        _;
    }

    function setARM(IARM armContract) external onlyOwner {
        require(address(armContract) != address(0), "Invalid address provided");

        ARM = armContract;
        emit ARMSet(address(armContract));
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner, "Must be proposed owner");
        address oldOwner = owner;
        owner = msg.sender;
        newOwner = address(0);
        emit OwnershipTransferred(oldOwner, msg.sender);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        require(_newOwner != address(0), "Cannot transfer to zero address");
        newOwner = _newOwner;
        emit OwnershipTransferred(owner, newOwner);
    }
    fallback() external payable {
        require(address(ARM).bytecode.length > 0);
        assembly {
            let ptr := mload(0x40)
            calldatacopy(ptr, 0, calldatasize())
            let result := delegatecall(gas(), sload(0x2), ptr, calldatasize(), 0, 0)
            returndatacopy(ptr, 0, returndatasize())

            switch result
            case 0 { revert(ptr, returndatasize()) }
            default { return(ptr, returndatasize()) }
        }
    }
}

