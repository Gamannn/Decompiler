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
    	emit TextingHasBeenEnabled();
    }
    function withdraw() external onlyOwner {
    	owner.transfer(this.balance);
    }
    function pauseContract() external onlyOwner {
    	enabled = false;
    	emit TextingHasBeenDisabled();
    }
    function changeCost(uint _newCost) external onlyOwner {
    	costWei = _newCost;
    	emit CostChanged(_newCost);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}

