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
    using SafeMath for uint256;
    mapping(address => uint256) private investments;
    mapping(address => uint256) private withdrawals;
    mapping(address => uint256) private referrer;
    mapping(address => uint256) public checkInvestments;
    uint256 public minimum = 1 ether;
    uint256 public step = 1 days;
    address public ownerWallet;
    address public owner;
    address public bounty;
    address public bountyManager;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isHuman() {
        address _addr = msg.sender;
        require(
            tx.origin == _addr,
            "Sorry humans only"
        );
        _;
    }

    function checkReferral(address _investor) public view returns (uint256) {
        return referrer[_investor];
    }
    function withdraw() public isHuman returns(bool){
        require(checkInvestments[msg.sender] > 0);
        uint256 interestRate = getBalance(msg.sender);
        if(interestRate < this.balance){
            if(interestRate > 0){
                withdrawals[msg.sender] = withdrawals[msg.sender].add(interestRate);
                msg.sender.transfer(interestRate);
                emit Withdraw(msg.sender, interestRate);
            }else{
                return false;
            }
        }else{
            return false;
        }
    }
    function transferOwnership(address newOwnerWallet, address newOwner) public {
        require(msg.sender == owner);
        require(newOwner != address(0));

        emit OwnershipTransferred(ownerWallet, newOwnerWallet);
        ownerWallet = newOwnerWallet;
        owner = newOwner;
    }
    function checkWithdrawals(address _investor) public view returns (uint256) {
        return withdrawals[_investor];
    }
    function checkBalance() public view returns (uint256) {
        return getBalance(msg.sender);
    }
    function updateReferral(address _referral, uint256 _amount) public {
        require(msg.sender == bountyManager);
        referrer[_referral] = referrer[_referral].add(_amount);
    }
    function getBalance(address _investor) public view returns (uint256) {
        uint256 minutesCount = now.sub(investments[_investor]).div(1 minutes);
        uint256 percent = minimum.mul(minutesCount).div(step);
        uint256 different = percent.sub(checkInvestments[_investor]);
        uint256 balance = different.add(withdrawals[_investor]);

        return balance;
    }
    function () external payable isHuman {
        require(msg.value >= minimum);

        if (investments[msg.sender] > 0 && checkBalance()) {
            withdrawals[msg.sender] = investments[msg.sender].add(msg.value);
            investments[msg.sender] = 0;
            emit Withdraw(msg.sender, investments[msg.sender]);
        }

        investments[msg.sender] = investments[msg.sender].add(msg.value);
        timestamp[msg.sender] = now;

        ownerWallet.transfer(msg.value.div(20));
        bounty.transfer(msg.value.div(20));

        emit Invest(msg.sender, msg.value);
    }
}

