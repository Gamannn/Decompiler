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

contract Stash {
    using SafeMath for uint256;
    mapping(address => uint256) investments;
    mapping(address => uint256) joined;
    mapping(address => uint256) public checkWithdrawals;
    mapping(address => address payable) public checkReferral;
    uint256 public step = 1 days;
    uint256 public minimum = 0.1 ether;
    uint256 public stakingRequirement = 100 ether;
    address payable public ownerWallet;
    address payable public owner;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isOwner(){
        require(msg.sender==owner);
        _;
    }

    function withdraw() public returns(bool){
        require(investments[msg.sender] > 0);
        uint256 interestRate = getBalance(msg.sender);
        if(interestRate < address(this).balance && interestRate>0){
            investments[msg.sender] = investments[msg.sender].add(checkWithdrawals[msg.sender]);
            msg.sender.transfer(interestRate);
            emit Withdraw(msg.sender, interestRate);
            return true;
        }else{
            return false;
        }
    }
    function transferOwnership(address newOwner, address newOwnerWallet) public isOwner{
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        ownerWallet = address(uint160(newOwnerWallet));
    }
    function checkInvestments(address _investor) public view returns (uint256){
        return investments[_investor];
    }
    function bounty() public{
        uint256 balance = getBalance(msg.sender);
        if(balance>=minimum && balance<address(this).balance){
            investments[msg.sender] = 0;
            msg.sender.transfer(balance);
            emit Withdraw(msg.sender,balance);
        }
    }
    function checkBalance() public view returns(uint256){
        return getBalance(msg.sender);
    }
    function buy(address referral) public payable{
        require(msg.value>=minimum);
        if(referral!=address(0)&&referral!=msg.sender&&investments[referral]>=stakingRequirement){
            investments[referral] = investments[referral].add(msg.value.mul(10).div(100));
        }
        if(investments[msg.sender]>0){
            checkWithdrawals[msg.sender]=getBalance(msg.sender);
        }
        investments[msg.sender] = investments[msg.sender].add(msg.value);
        joined[msg.sender] = now;
        ownerWallet.transfer(msg.value.mul(10).div(100));
        emit Invest(msg.sender,msg.value);
    }
    function getBalance(address _investor) view public returns(uint256){
        uint256 minutesCount = now.sub(joined[_investor]).div(1 minutes);
        uint256 percent = investments[_investor].mul(step).div(1440);
        uint256 different = percent.mul(minutesCount).div(1440);
        uint256 balance = different.sub(checkWithdrawals[_investor]);
        return balance;
    }
    function () external payable{
        invest();
    }
}

