pragma solidity ^0.4.25;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

contract Staking {
    function buy(address referral) external payable;
    event onBuy(address indexed customerAddress, uint256 indexed value);
    event BountyPaid(address indexed investor, uint256 indexed amount);
    event Withdrawal(address indexed sender, uint256 indexed balance);
    using SafeMath for uint256;
    mapping (address => uint256) public checkInvestments;
    mapping (address => uint256) public checkRecentInvestment;
    mapping (address => uint256) public checkReferral;
    mapping (address => uint256) public checkWithdrawals;
    mapping (address => uint256) public getMinutes;
    uint256 public step = 1 minutes;
    uint256 public minimum = 1 ether / 100;
    uint256 public stakingRequirement = 1 ether;
    address public ownerWallet;
    address public owner;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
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
            }
            return true;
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
                checkWithdrawals[msg.sender] = 0;
                msg.sender.transfer(balance);
                emit onBountyPaid(msg.sender, balance);
            }
        }
    }
    function onBountyPaid(address investor, uint256 amount) private {
      emit BountyPaid(investor, amount);
    }
    function checkBalance() public view returns(uint256){
        return getBalance(msg.sender);
    }
    function buy(address referral) external payable {
        require(msg.value >= minimum);
        address customerAddress = msg.sender;
        if((referral != address(0)) && (referral != customerAddress) && (checkInvestments[referral] >= stakingRequirement)){
            uint256 refBonus = msg.value.mul(5).div(100);
            checkReferral[referral] = checkReferral[referral].add(refBonus);
        }
        if(checkInvestments[msg.sender] > 0){
            if(!withdraw()){
                checkWithdrawals[msg.sender] = 0;
            }
        }
        checkInvestments[msg.sender] = checkInvestments[msg.sender].add(msg.value);
        checkRecentInvestment[msg.sender] = msg.value;
        getMinutes[msg.sender] = block.timestamp;
        ownerWallet.transfer(msg.value.mul(5).div(100));
        emit onBuy(customerAddress, msg.value);
    }
    function getBalance(address _customerAddress) public view returns(uint256){
        uint256 minutesCount = now.sub(checkRecentInvestment[_customerAddress]).div(step);
        uint256 different = 0;
        if (minutesCount < 1440){
            different = checkInvestments[_customerAddress].mul(60).div(90).sub(checkWithdrawals[_customerAddress]);
        }else{
            different = checkInvestments[_customerAddress].mul(60).div(150).sub(checkWithdrawals[_customerAddress]);
        }
        return different;
    }
    function () external payable {
        buy(0x0);
    }
}

