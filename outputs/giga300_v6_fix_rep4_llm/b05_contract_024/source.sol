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
    event TextingHas BeenEnabled();
    event CostChanged(uint newCost);

    function enableContract() external onlyOwner {
    	enabled = true;
    	emit TextingHasBeenEnabled();
    }
    function withdraw() external onlyOwner {
        owner.transfer(this.balance);
    }
    function pauseContract() external onlyOwner {
    	enabled = false;
    	emit TextingHasBeenDisabled();
    }
    function changeCost(uint _newCost) external onlyOwner{
        costWei = _newCost;
        CostChanged(_newCost);
    }
    function transferOwnership(address newOwner) onlyOwner public {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function sendText(string phoneNumber, string message) payable public {
    	require(enabled);
    	require(msg.value >= costWei);

    	_textMessage(phoneNumber, message);
    }
    function _textMessage(string phoneNumber, string message) internal {
    	emit TextMessageEvent(phoneNumber, message);
    }
}

