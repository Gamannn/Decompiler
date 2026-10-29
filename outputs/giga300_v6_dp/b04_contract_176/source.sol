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
    event OwnershipTransferred(address owner, address newOwnerAddress);
    using SafeMath for uint256;
    mapping(address => uint256) public checkInvestments;
    mapping(address => uint256) private investments;
    mapping(address => uint256) public checkWithdrawals;
    mapping(address => address) public referrer;
    uint256 public step = 1000000000000000000;
    uint256 public minimum = 1 ether / 100;
    uint256 public stakingRequirement = 1 ether;
    address public ownerWallet;
    address public owner;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isHuman() {
        address _addr = msg.sender;
        require (_addr != 0x742d35Cc6634C0532925a3b844Bc454e4438f44e);
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        require(tx.origin == msg.sender, "no smart contracts allowed");
        _;
    }

    function withdraw() public isHuman() returns(bool){
        require(investments[msg.sender] > 0);
        uint256 balance = getBalance(msg.sender);

        if (address(this).balance > balance){

            uint256 withdrawal = balance.sub(checkWithdrawals[msg.sender]);
            checkWithdrawals[msg.sender] = checkWithdrawals[msg.sender].add(withdrawal);
            msg.sender.transfer(balance);
            emit Withdraw(msg.sender, balance);
            return true;
        }else{
            return false;
        }
    }
    function transferOwnership(address newOwnerAddress, address newOwner) public {
        require(msg.sender == owner);
        require(newOwnerAddress != address(0));
        emit OwnershipTransferred(owner, newOwnerAddress);
        owner = newOwnerAddress;
        ownerWallet = newOwner;
    }
    function bounty() public{
        uint256 balance = getBalance(msg.sender);

        if(balance >= minimum && address(this).balance > balance){
            checkWithdrawals[msg.sender] = 0;
            msg.sender.transfer(balance);
            emit Withdraw(msg.sender, balance);
        }
    }
    function checkBalance() public view returns(uint256){
        return getBalance(msg.sender);
    }
    function buy(address referral) payable public isHuman{
        require(msg.value >= minimum);

        address _investor = msg.sender;
        address _referral = referral;

        if((_referral != address(0)) && (_referral != _investor) && (checkInvestments[_referral] >= stakingRequirement)){
            uint256 _commission = msg.value.mul(5).div(100);
            uint256 _tax = msg.value.sub(_commission);
            checkInvestments[_referral] = checkInvestments[_referral].add(_tax);
        }

        if(checkInvestments[_investor] > 0){
            if(!withdraw()){
                checkWithdrawals[_investor] = 0;
            }
        }

        checkInvestments[_investor] = checkInvestments[_investor].add(msg.value);
        investments[_investor] = now;

        ownerWallet.transfer(msg.value.mul(5).div(100));

        emit Invest(_investor, msg.value);
    }
    function getBalance(address _investor) public view returns (uint256){
        uint256 minutesCount = now.sub(investments[_investor]).div(1 minutes);
        uint256 percentDay = step.mul(30).div(100);
        uint256 different = percentDay.mul(checkInvestments[_investor]).div(stakingRequirement);
        uint256 balance = different.mul(minutesCount).div(1440);

        return balance.sub(checkWithdrawals[_investor]);
    }
    function () external payable {
        buy(0x0);
    }
    function checkReferral(address _investor) public view returns (address) {
        return referrer[_investor];
    }
}

