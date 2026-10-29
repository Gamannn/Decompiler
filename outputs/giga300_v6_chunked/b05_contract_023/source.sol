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
    mapping(address => uint256) public checkInvestments;
    mapping(address => uint256) public checkReferral;
    mapping(address => uint256) public checkWithdrawals;
    mapping(address => uint256) public getBalance;
    uint256 public minimum = 1 ether;
    uint256 public step = 10;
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

        uint256 amount = calculateYield(msg.sender);

        if (amount < address(this).balance){

            if(amount > 0){
                checkWithdrawals[msg.sender] = checkWithdrawals[msg.sender].add(amount);
                msg.sender.transfer(amount);
                emit Withdrawal(msg.sender, amount);
            }else{
                return true;
            }
        }else{
            return false;
        }
    }
    function calculateYield(address _investor) internal view returns(uint256){
        uint256 secondsPassed = min(now.sub(checkReferral[_investor]), 365 days);
        return (((secondsPassed.mul(getBalance[_investor])).div(100)).mul(step));
    }
    function min(uint256 a, uint256 b) internal pure returns (uint256) {
        return a < b ? a : b;
    }
    function transferOwnership(address newOwner, address newOwnerWallet) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
      ownerWallet = newOwnerWallet;
    }
    function checkBalance()
    public
    view
    returns(uint256)
    {
        return calculateYield(msg.sender);
    }
    function updateReferral(address _referral, uint256 _value)
    external
    onlyBountyManager
    {
        checkReferral[_referral] = _value.add(checkReferral[_referral]);
    }
    function () external payable {
        require(msg.value >= minimum);

        if(getBalance[msg.sender] > 0 && check()) {
            checkWithdrawals[msg.sender] = 0;
        }

        checkInvestments[msg.sender] = checkInvestments[msg.sender].add(msg.value);
        checkReferral[msg.sender] = now;

        ownerWallet.transfer(msg.value.div(1000).mul(5));

        bountyManager.transfer(msg.value.div(1000).mul(5));
        emit Deposit(msg.sender, msg.value);
    }
    function check() private returns(bool){
        uint256 amount = payoutAmount();
        if(amount > 0 && amount < this.balance) {
            getBalance[msg.sender] = getBalance[msg.sender].add(amount);
            msg.sender.transfer(amount);
            emit Withdrawal(msg.sender, amount);
            return true;
        } else {
            return false;
        }
    }
    function payoutAmount() private view returns(uint256){
        return getBalance[msg.sender].mul(step).div(100);
    }
}

