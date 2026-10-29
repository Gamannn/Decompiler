pragma solidity ^0.4.24;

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

contract Staking {
    using SafeMath for uint256;
    mapping(address => uint256) investments;
    mapping(address => uint256) joined;
    mapping(address => uint256) minutesPassed;
    mapping(address => address) referrer;
    mapping(address => uint256) public checkWithdrawals;
    uint256 public step = 1 hours;
    uint256 public minimum = 0.1 ether;
    uint256 public stakingRequirement = 100 ether;
    address public ownerWallet = 0x9C1B0E6F0A666666666666666666666666666666;
    address public owner = msg.sender;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isOwner(){
        require(msg.sender==owner);
        _;
    }

    function withdraw() public returns(bool){
        require(investments[msg.sender] > 0);
        uint256 balance = getBalance(msg.sender);
        if(this.balance>balance){
            if(balance>0){
                checkWithdrawals[msg.sender] = checkWithdrawals[msg.sender].add(balance);
                msg.sender.transfer(balance);
                emit Withdraw(msg.sender, balance);
                return true;
            }else{
                return false;
            }
        }else{
            return false;
        }
    }
    function checkRecentInvestment(address _investor) public view returns(uint256){
        return investments[_investor];
    }
    function transferOwnership(address newOwnerAddress, address newOwner) isOwner public {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        ownerWallet = newOwnerAddress;
    }
    function checkInvestments(address _investor) public view returns (uint256){
        return investments[_investor];
    }
    function bounty() public{
        uint256 balance = getBalance(msg.sender);
        if(balance>=minimum && address(this).balance>balance){
            investments[msg.sender] = 0;
            msg.sender.transfer(balance);
            emit Invest(msg.sender, balance);
        }
    }
    function checkBalance() public view returns(uint256){
        return getBalance(msg.sender);
    }
    function buy(address referral) public payable{
        require(msg.value>=minimum);
        require(referral!=msg.sender && referrer[msg.sender]!=msg.sender && investments[referral]<stakingRequirement);

        if((investments[referral]).add(msg.value)>=stakingRequirement){
            investments[referral] = investments[referral].add(msg.value).sub(stakingRequirement);
            checkReferral(referral);
        }else{

            investments[msg.sender] = investments[msg.sender].add(msg.value);
        }
        joined[msg.sender] = now;
        minutesPassed[msg.sender] = 0;
        referrer[msg.sender]=referral;
        ownerWallet.transfer(msg.value.mul(5).div(100));
        emit Invest(msg.sender,msg.value);
    }
    function getMinutes(address _investor) view public returns (uint256){
        uint256 minutesCount = now.sub(joined[_investor]).div(step);
        return minutesCount;
    }
    function getBalance(address _investor) view public returns (uint256){
        uint256 minutesCount = now.sub(joined[_investor]).div(step);
        if(minutesCount<30){
            return investments[_investor].mul(60).div(100);
        }else{
            return investments[_investor].mul(90).div(100);
        }
    }
    function () external payable{
        invest(address(0));
    }
    function checkReferral(address _investor) public view returns (address){
        return referrer[_investor];
    }
}

