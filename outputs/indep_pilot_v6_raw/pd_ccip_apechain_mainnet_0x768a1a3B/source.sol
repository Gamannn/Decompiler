pragma solidity ^0.8.0;

contract ARMProxy {
    address public owner;
    address private newOwner;
    string public constant typeAndVersion = "ARMProxies 1.0.0";
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner, "Ownable: caller is not the owner");
        _;
    }
    event NewARM(address indexed oldArm, address indexed newArm);

    function setARM(ARMInterface arm_) external onlyOwner {
        address newArmAddress = address(arm_);
        require(newArmAddress != address(0), "Invalid address provided");

        ARMInterface currentArm = ARMInterface(address(this));
        address oldArmAddress = address(currentArm.arm());
        currentArm.setARM(newArmAddress);

        emit NewARM(oldArmAddress, newArmAddress);
    }
    function acceptOwnership() external {
        require(msg.sender == newOwner, "Must be proposed owner");

        owner = msg.sender;
        delete newOwner;

        emit OwnershipTransferred(owner, msg.sender);
    }
    function transferOwnership(address _newOwner) external onlyOwner {
        newOwner = _newOwner;
        emit OwnershipTransferred(owner, newOwner);
    }
}


// dropped 1 malformed fragment(s) from the model output
