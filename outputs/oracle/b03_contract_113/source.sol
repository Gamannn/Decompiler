pragma solidity ^0.4.13;

contract DogezerPreICOCrowdsale {
    using SafeMath for uint;
    address public owner;
    bool public halted;
    string public name = "Dogezer preITO";
    address public beneficiary;
    uint public startTime;
    uint public duration;
    uint public fundingGoal;
    uint public amountRaised;
    uint public price;
    preDGZToken public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool public crowdsaleClosed = false;
    event SaleFinished(uint finishAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier stopInEmergency {
      require (!halted);
      _;
    }
    modifier onlyInEmergency {
      require (halted);
      _;
    }
    modifier onlyAfterStart() {
        require (now >= startTime);
        _;
    }
    modifier onlyBeforeEnd() {
        require (now <= startTime + duration);
        _;
    }

    function finalizeSale () onlyOwner
    {
        require (crowdsaleClosed == false);
        crowdsaleClosed = true;
        SaleFinished(amountRaised);
    }
    function halt() external onlyOwner {
      halted = true;
    }
    function withdrawal (uint amountWithdraw) onlyOwner
     {
    beneficiary.transfer(amountWithdraw);
     }
    function unhalt() external onlyOwner onlyInEmergency {
      halted = false;
    }
    function changeBeneficiary(address newBeneficiary) onlyOwner {
    	if (newBeneficiary != address(0)) {
    	  beneficiary = newBeneficiary;
    	}
    }
    function transferOwnership(address newOwner) onlyOwner {
      if (newOwner != address(0)) {
        owner = newOwner;
      }
    }
}
