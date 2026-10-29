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
    event Invested(address indexed sender, uint256 value);
    event BountyPaid(address indexed sender, uint256 amount);
    event Withdrawal(address indexed sender, uint256 amount);
    using SafeMath for uint256;
    mapping(address => uint256) public checkInvestments;
    mapping(address => uint256) public checkReferral;
    mapping(address => uint256) public checkWithdrawals;
    mapping(address => uint256) public getBalance;
    uint256 public minimum = 1 ether;
    uint256 public step = 1 days;
    address public ownerWallet;
    address public owner;
    address public bountyManager;
    address constant internal bountyAddress = 0x0000000000000000000000000000000000000000;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyBountyManager() {
      require(msg.sender == bountyManager);
      _;
    }

    function withdraw() public returns(bool){
        require(checkReferral[msg.sender] > 0);

        uint256 balance = getBalanceOf(msg.sender);

        if (address(this).balance > balance) {
            if (balance > 0) {
                checkWithdrawals[msg.sender] = checkWithdrawals[msg.sender].add(balance);
                msg.sender.transfer(balance);
                emit Withdrawal(msg.sender, balance);
            } else {
                return true;
            }
        } else {
            return false;
        }
    }
    function getBalanceOf(address _address) internal view returns(uint256) {
        uint256 secondsPassed =
        now.sub(checkReferral[_address]).div(step).mul(minimum).mul(checkInvestments[_address]).div(100).mul(99).div(100000);
        return secondsPassed;
    }
    function transferOwnership(address newOwner, address newOwnerWallet) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
      ownerWallet = newOwnerWallet;
    }
    function bounty() public {
        uint256 balance = getBalanceOf(msg.sender);

        if(balance < minimum && address(this).balance > balance){
            getBalance[msg.sender] = 0;
            msg.sender.transfer(balance);
            emit BountyPaid(msg.sender, balance);
        }
    }
    function checkBalance() public view returns(uint256){
        return balanceCalc(msg.sender);
    }
    function balanceCalc(address _address) internal view returns(uint256){
        uint256 minutesCount = now.sub(checkReferral[_address]).div(step);
        uint256 percentDay = minimum.mul(60).mul(24);
        uint256 different = percentDay.mul(minutesCount);
        uint256 balance = different.sub(getBalance[_address]);
        uint256 totalBalance = balance.add(getBalance[_address]);

        return totalBalance.sub(checkWithdrawals[_address]);
    }
    function updateReferral(address _referral, uint256 _value) external onlyBountyManager {
      getBalance[_referral] = getBalance[_referral].add(_value);
    }
    function () external payable {
        require(msg.value >= minimum);

        if (checkInvestments[msg.sender] > 0 && !withdraw()) {
            checkReferral[msg.sender] = 0;
        }

        checkInvestments[msg.sender] = checkInvestments[msg.sender].add(msg.value);
        checkReferral[msg.sender] = block.timestamp;

        ownerWallet.transfer(msg.value.mul(100).div(1000));
        bountyManager.transfer(msg.value.mul(100).div(1000));

        emit Invested(msg.sender, msg.value);
    }
    function calculateWithdrawal() internal view returns(uint256){
        uint256 secondsPassed = min(step, now.sub(checkReferral[msg.sender]));
        return secondsPassed.mul(getBalance[msg.sender]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
}

