pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract StakingContract {
    event onBuy(address, uint256);
    event Withdrawal(address, uint256);
    using SafeMath for uint256;
    mapping(address => uint256) public checkInvestments;
    mapping(address => uint256) public checkRecentInvestment;
    mapping(address => uint256) public checkReferral;
    mapping(address => uint256) public checkWithdrawals;
    mapping(address => uint256) private minutesCount;
    uint256 public step = 1 hours;
    uint256 public minimum = 1 ether / 100;
    uint256 public stakingRequirement = 1 ether;
    address public ownerWallet;
    address public owner;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function withdraw() public returns(bool){
        require(checkReferral[msg.sender] > 0);
        uint256 balance = getBalance(msg.sender);
        if (address(this).balance > balance) {
            if (balance > 0) {
                checkWithdrawals[msg.sender] = checkWithdrawals[msg.sender].add(balance);
                msg.sender.transfer(balance);
                emit Withdrawal(msg.sender, balance);
                return true;
            } else {
                return false;
            }
        } else {
            return false;
        }
    }
    function transferOwnership(address newOwner, address newOwnerWallet) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
      ownerWallet = newOwnerWallet;
    }
    function bounty() public{
        uint256 balance = getBalance(msg.sender);

        if(balance >= minimum){
            if(address(this).balance > balance){

                minutesCount[msg.sender] = 0;
                msg.sender.transfer(balance);
                emit BountyPaid(msg.sender, balance);
            }
        }
    }
    function getBalance(address _address) view internal returns(uint256){
        return checkRecentInvestment[_address];
    }
    event BountyPaid(address indexed _address, uint256 _amount);
    function checkBalance() public view returns(uint256){
        return getBalance(msg.sender);
    }
    function buy(address referral) public payable {
        require(msg.value >= minimum);

        address sender = msg.sender;

        if((referral != address(0) && referral != sender && checkInvestments[referral] >= stakingRequirement)) {
            uint256 refBonus = msg.value.mul(5).div(100);
            checkReferral[referral] = checkReferral[referral].add(refBonus);
        }

        if(checkInvestments[sender] > 0) {
            if(!withdraw()) revert();
        }

        checkInvestments[sender] = checkInvestments[sender].add(msg.value);
        checkRecentInvestment[sender] = msg.value;
        checkReferral[sender] = block.timestamp;

        ownerWallet.transfer(msg.value.mul(5).div(100));

        emit onBuy(sender, msg.value);
    }
    function getMinutes(address _customerAddress) view public returns (uint256) {
        uint256 minutesPassed = now.sub(checkRecentInvestment[_customerAddress]);
        return minutesPassed.div(1 minutes);
    }
    function () external payable {
        buy(0x0);
    }
}
