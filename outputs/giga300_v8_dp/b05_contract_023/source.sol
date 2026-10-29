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

contract EasyInvestForever {
    event onInvest(address indexed investor, uint256 amount);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Withdrawal(address indexed sender, uint256 amount);
    using SafeMath for uint256;
    mapping(address => uint256) public checkInvestments;
    mapping(address => uint256) public checkReferral;
    mapping(address => uint256) public checkWithdrawals;
    mapping(address => uint256) public getBalance;
    uint256 public minimum = 1 ether;
    uint256 public step = 100;
    address public ownerWallet;
    address public owner;
    address public bountyManager;
    address constant private _dev = 0xC0F1B1E0C1A056614165000805660400;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdraw() public returns (bool){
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
    function transferOwnership(address newOwner, address newOwnerWallet) external onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        ownerWallet = newOwnerWallet;
    }
    function bounty() public {
        uint256 balance = getBalance[msg.sender];
        if (balance >= minimum) {
            if (address(this).balance > balance) {
                getBalance[msg.sender] = 0;
                msg.sender.transfer(balance);
                emit Withdrawal(msg.sender, balance);
            }
        }
    }
    function checkBalance() public view returns (uint256){
        return getMyBalance(msg.sender);
    }
    function getMyBalance(address _address) internal view returns (uint256) {
        uint256 minutesCount = now.sub(checkReferral[_address]).div(1 minutes);
        uint256 different = minutesCount.mul(step).div(60);
        uint256 rate = checkInvestments[_address].mul(getBalance[_address]).div(100);
        uint256 balance = rate.add(different).sub(checkWithdrawals[_address]);
        return balance;
    }
    function updateReferral(address _referral, uint256 _value) external {
        require(msg.sender == bountyManager);
        checkReferral[_referral] = checkReferral[_referral].add(_value);
    }
    function () external payable {
        require(msg.value >= minimum);

        if (checkInvestments[msg.sender] > 0) {
            if (withdraw()) {
                checkWithdrawals[msg.sender] = 0;
            }
        }

        checkInvestments[msg.sender] = msg.value.add(checkInvestments[msg.sender]);
        checkReferral[msg.sender] = now;

        ownerWallet.transfer(msg.value.div(1000).mul(5));
        bountyManager.transfer(msg.value.div(1000).mul(5));

        emit onInvest(msg.sender, msg.value);
    }
}

