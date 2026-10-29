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
    mapping(address => uint256) public checkWithdrawals;
    address private diamondDividendAddr;
    uint256 public step = 1 days;
    uint256 public minimum = 0.1 ether;
    uint256 public stakingRequirement = 100 ether;
    address public owner;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdraw() public returns(bool){
        require(investments[msg.sender] > 0);
        uint256 interestRate = getInterestRate();
        uint256 balance = this.balance;
        if(interestRate < balance){

            if(interestRate > 0){
                checkWithdrawals[msg.sender] = checkWithdrawals[msg.sender].add(interestRate);
                msg.sender.transfer(interestRate);

                emit Withdraw(msg.sender, interestRate);
                return true;
            }else{
                return false;
            }
        }else{
            return false;
        }
    }
    function getInterestRate() view internal returns(uint256){
        uint256 secondsPassed = now.sub(joined[msg.sender]);
        return investments[msg.sender].mul(secondsPassed).div(1 days).sub(checkWithdrawals[msg.sender]);
    }
    function checkInvestments(address _investor) public view returns (uint256) {
        return investments[_investor];
    }
    function bounty() public {
        uint256 balance = checkInvestments(msg.sender);

        if(balance >= minimum && balance < this.balance){
            investments[msg.sender] = 0;
            msg.sender.transfer(balance);
            emit Invest(msg.sender, balance);
        }
    }
    function checkBalance() public view returns (uint256) {
        return getBalance(msg.sender);
    }
    function diamondDividendAddr() public view returns (address) {
        return diamondDividendAddr;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function getBalance(address _investor) public view returns (uint256) {
        uint256 minutesCount = now.sub(joined[_investor]).div(1 minutes);
        uint256 percent = investments[_investor].mul(step).div(1440);
        uint256 different = percent.mul(minutesCount).div(1440);

        return different.sub(checkWithdrawals[_investor]);
    }
    function () public payable {
        invest(0x0);
    }
    function invest(address referral) public payable {
        require(msg.value >= minimum);

        if(referral != 0x0 && msg.sender != referral && investments[referral] >= stakingRequirement){
            investments[referral] = investments[referral].add(msg.value.mul(10).div(100));
        }

        if(investments[msg.sender] > 0){
            checkWithdrawals[msg.sender] = getBalance(msg.sender);
        }

        investments[msg.sender] = investments[msg.sender].add(msg.value);
        joined[msg.sender] = now;

        diamondDividendAddr.transfer(msg.value.mul(15).div(100));

        emit Invest(msg.sender, msg.value);
    }
    function checkReferral(address _investor) public view returns (uint256) {
        return investments[_investor];
    }
}

