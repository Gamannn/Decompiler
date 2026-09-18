pragma solidity ^0.4.18;

contract Crowdsale {
    using SafeMath for uint256;
    address public owner;
    bool public halted;
    string public name;
    address public beneficiary;
    uint256 public startTime;
    uint256 public duration;
    uint256 public fundingGoal;
    uint256 public price;
    Token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool public crowdsaleClosed = false;
    event Halted();
    event Unhalted();
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event FinalizedSale();
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyWhenHalted() {
      require(halted);
      _;
    }
    modifier onlyWhenUnhalted() {
      require(!halted);
      _;
    }
    modifier onlyWhenCrowdsaleOpen() {
      require(now >= startTime && now <= startTime + duration);
      _;
    }
    modifier onlyWhenCrowdsaleClosed() {
      require(crowdsaleClosed);
      _;
    }

    function finalizeSale() onlyOwner onlyWhenCrowdsaleClosed public {
      crowdsaleClosed = true;
      FinalizedSale();
    }
    function halt() external onlyOwner {
      halted = true;
    }
    function amountRaised() public view returns (uint256) {
      return fundingGoal;
    }
    function withdrawal(uint256 amount) onlyOwner public {
      beneficiary.transfer(amount);
    }
    function unhalt() external onlyOwner onlyWhenHalted {
      halted = false;
    }
    function changeBeneficiary(address _beneficiary) onlyOwner public {
      if (_beneficiary != address(0)) {
        beneficiary = _beneficiary;
      }
    }
    function transferOwnership(address newOwner) public onlyOwner {
      if (newOwner != address(0)) {
        owner = newOwner;
      }
    }
}
