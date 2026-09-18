pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Crowdsale {
    using SafeMath for uint256;
    address public owner;
    bool public halted;
    string public name;
    address public beneficiary;
    uint public startTime;
    uint public duration;
    uint public fundingGoal;
    uint public amountRaised;
    uint public price;
    Token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool public crowdsaleClosed = false;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Halted();
    event Unhalted();
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyPayloadSize(uint size) {
       assert(msg.data.length >= size + 4);
       _;
    }
    modifier canHalt(Haltable haltable) {
        require(!haltable.halted());
        _;
    }
    modifier cannotHalt(Haltable haltable) {
        require(haltable.halted());
        _;
    }

    function finalizeSale() external onlyOwner {
        require(!crowdsaleClosed);

        crowdsaleClosed = true;
        FundTransfer(tokenReward, amountRaised, false);
    }
    function halt() external onlyOwner {
        halted = true;
    }
    function balanceOf(address investor) constant public returns (uint256) {
        return balanceOf[investor];
    }
    function withdrawal(uint amount) external onlyOwner {
        beneficiary.transfer(amount);
    }
    function unhalt() external onlyOwner canHalt(Unhaltable(this)) {
        super.unhalt();
    }
    function changeBeneficiary(address _beneficiary) external onlyOwner {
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
