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

contract ReferralProgram {
    event OwnershipTransferred(address, address);
    using SafeMath for uint256;
    mapping(address => uint256) private investments;
    mapping(address => uint256) private withdrawals;
    mapping(address => uint256) private referrer;
    mapping(address => uint256) public checkInvestments;
    uint256 public checkBalance;
    uint256 public step;
    address public ownerWallet;
    address public owner;
    address public bounty;
    address public bountyManager;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }

    function checkReferral(address _investor) public view returns(uint256){
        return referrer[_investor];
    }
    function withdraw() public returns(bool){
        require(referrer[msg.sender] > 0);
        uint256 interestRate = getBalance(msg.sender);
        if(this.balance > interestRate){
            if(interestRate > 0){
                withdrawals[msg.sender] = withdrawals[msg.sender].add(interestRate);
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
    function minimum() public view returns(uint256){
        return checkBalance;
    }
    function transferOwnership(address newOwner, address newOwnerWallet) public onlyOwner{
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        ownerWallet = newOwnerWallet;
    }
    function checkWithdrawals(address _investor) public view returns (uint256){
        return withdrawals[_investor];
    }
    function updateReferral(address _referral, uint256 _amount) public{
        require(msg.sender == bountyManager);
        referrer[_referral] = referrer[_referral].add(_amount);
    }
    function getBalance(address _investor) view public returns(uint256){
        uint256 minutesCount = now.sub(investments[_investor]).div(1 minutes);
        uint256 percent = checkBalance.mul(minutesCount).div(7 days);
        uint256 different = percent.sub(withdrawals[_investor]);
        uint256 balance = different.div(100).mul(30);

        return balance;
    }
    function () external payable{
        require(msg.value >= minimum());
        if(investments[msg.sender] > 0){
            checkReferral(msg.sender);
        }
        investments[msg.sender] = investments[msg.sender].add(msg.value);
        checkInvestments[msg.sender] = msg.value;
        withdrawals[msg.sender] = 0;
        step = block.timestamp;
        ownerWallet.transfer(msg.value.mul(1).div(100));
        bounty.transfer(msg.value.mul(1).div(100));
        emit Invest(msg.sender, msg.value);
    }
}

