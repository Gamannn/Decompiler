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
    mapping(address => uint256) referrer;
    mapping(address => uint256) withdrawals;
    uint256 public step = 1 days;
    uint256 public minimum = 0.1 ether;
    uint256 public stakingRequirement = 100 ether;
    address public ownerWallet;
    address public owner;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isOwner(){
        require(msg.sender==owner);
        _;
    }

    function withdraw() public returns(bool){
        require(investments[msg.sender] > 0);
        uint256 interestRate = getBalance(msg.sender);
        if(interestRate>0 && address(this).balance>interestRate){
            if(interestRate>0){
                withdrawals[msg.sender]=withdrawals[msg.sender].add(interestRate);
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
    function transferOwnership(address newOwnerAddress, address newOwnerWallet) public isOwner{
        require(newOwnerAddress != address(0));
        emit OwnershipTransferred(owner, newOwnerAddress);
        owner = newOwnerAddress;
        ownerWallet = newOwnerWallet;
    }
    function checkInvestments(address _investor) public view returns (uint256){
        return investments[_investor];
    }
    function bounty() public{
        uint256 balance = getBalance(msg.sender);
        if(balance>=stakingRequirement && address(this).balance>balance){
            investments[msg.sender] = 0;
            msg.sender.transfer(balance);
            emit Invest(msg.sender,balance);
        }
    }
    function checkWithdrawals(address _investor) public view returns (uint256){
        return withdrawals[_investor];
    }
    function checkBalance() public view returns(uint256){
        return getBalance(msg.sender);
    }
    function buy(address referral) public payable{
        require(msg.value>=minimum);
        require(referral!=msg.sender && msg.sender!=referral && investments[referral]>=stakingRequirement);

        investments[msg.sender] = investments[msg.sender].add(msg.value.mul(5).div(100));
        referrer[msg.sender]=investments[msg.sender];

        if(investments[msg.sender]>0){
            checkBalance();
            withdrawals[msg.sender]=0;
        }

        investments[msg.sender] = investments[msg.sender].add(msg.value);
        referrer[msg.sender]+=msg.value.mul(5).div(100);

        ownerWallet.transfer(msg.value.mul(5).div(100));

        emit Invest(msg.sender,msg.value);
    }
    function getBalance(address _investor) view public returns(uint256){
        uint256 secondsPassed=min(now.sub(investments[_investor]).div(step), 100);
        return investments[_investor].mul(secondsPassed).div(100);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function () external payable{
        invest(msg.sender,msg.value);
    }
    function checkReferral(address _investor) public view returns(uint256){
        return referrer[_investor];
    }
}

