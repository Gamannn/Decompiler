pragma solidity ^0.4.18;

contract TextMessageService {
    address public owner;
    uint public costWei = 0.001 ether;
    bool public enabled = true;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function enableContract() external onlyOwner {
        enabled = true;
        Enabled();
    }
    function Enabled() internal pure returns (bytes32 response) {
        return "Testing has been enabled";
    }
    function withdraw() external onlyOwner {
        owner.transfer(this.balance);
    }
    function pauseContract() external onlyOwner {
        enabled = false;
        Paused();
    }
    function Paused() internal pure returns (bytes32 response) {
        return "Testing has been disabled";
    }
    function changeCost(uint _newCostWei) external onlyOwner {
        costWei = _newCostWei;
        CostChanged(_newCostWei);
    }
    function CostChanged(uint _newCostWei) internal pure returns (bytes32 response) {
        return "New cost set to: " + (_newCostWei / 1 finney);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function sendText(string phoneNumber, string message) payable public {
    	require(enabled);

    	require(msg.value >= costWei);

    	_textMessage(phoneNumber, message);
    }
    function _textMessage(string phoneNumber, string message) internal {
    	TextMessageLog(phoneNumber, message);
    }
}

