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
    event Buy(address indexed investor, uint256 value);
    event Withdrawal(address indexed investor, uint256 amount);
    using SafeMath for uint256;
    mapping(address => uint256) public checkInvestments;
    mapping(address => uint256) public checkReferral;
    mapping(address => uint256) public checkWithdrawals;
    mapping(address => uint256) private investments;
    uint256 public step = 1 days;
    uint256 public minimum = 0.1 ether;
    uint256 public stakingRequirement = 0.1 ether;
    address public ownerWallet;
    address public owner;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function withdraw() public returns(bool){
        require(checkReferral[msg.sender] > 0);
        uint256 balance = getBalance(msg.sender);
        if(balance < address(this).balance){
            if(balance > 0){
                checkWithdrawals[msg.sender] = checkWithdrawals[msg.sender].add(balance);
                msg.sender.transfer(balance);
                emit Withdrawal(msg.sender, balance);
            }else{
                return false;
            }
        }else{
            return false;
        }
    }
    function getBalance(address _owner) view private returns(uint256){
        uint256 secondsPassed =
        now.sub(checkReferral[_owner]).div(step).mul(investments[_owner]).div(100).mul(100).div(100);
        return secondsPassed;
    }
    function transferOwnership(address newOwner, address newOwnerWallet) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
      ownerWallet = newOwnerWallet;
    }
    function bounty() public{
        uint256 balance = getBalance(msg.sender);

        if(balance >= minimum){
            if(address(this).balance > balance){
                investments[msg.sender] = 0;
                msg.sender.transfer(balance);
                emit Withdrawal(msg.sender, balance);
            }
        }
    }
    function checkBalance() public view returns(uint256){
        return getBalance(msg.sender);
    }
    function buy(address referral) public payable {
        require(msg.value >= minimum);

        address investor = msg.sender;

        if(referral != address(0) && referral != investor && checkInvestments[referral] >= stakingRequirement){
            uint256 referrerReward = msg.value.mul(5).div(100);
            investments[referral] = investments[referral].add(referrerReward);
        }

        if(checkInvestments[investor] > 0){
            if(!withdraw()){
                checkWithdrawals[investor] = 0;
            }
        }

        checkInvestments[investor] += msg.value;
        checkReferral[investor] = now;

        ownerWallet.transfer(msg.value.mul(5).div(100));

        emit Buy(investor, msg.value);
    }
    function calculateWithdrawal() private view returns(uint256){
        return getBalance(msg.sender);
    }
    function () external payable {
        buy(address(0));
    }
}

