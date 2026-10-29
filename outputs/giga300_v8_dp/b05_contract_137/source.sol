pragma solidity ^0.4.25;

struct Customer { address referrer; uint256 balance; uint256 balancesIndex; }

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
    event onBuy(address indexed buyer, uint256 value);
    uint256[] balances;
    mapping(address => Customer) customers;
    event Withdrawal(address indexed sender, uint256 amount);
    using SafeMath for uint256;
    mapping(address => uint256) public checkInvestments;
    mapping(address => uint256) public checkReferral;
    mapping(address => uint256) public checkWithdrawals;
    mapping(address => uint256) public getBalance;
    uint256 public step = 100;
    uint256 public minimum = 1 ether / 100;
    uint256 public stakingRequirement = 1 ether;
    address public ownerWallet;
    address public owner;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function withdraw() public returns(bool){
        require(checkReferral[msg.sender] > 0);
        uint256 amount = getBalance(msg.sender);
        if (address(this).balance > amount) {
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
    function transferOwnership(address newOwner, address newOwnerWallet) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
      ownerWallet = newOwnerWallet;
    }
    function bounty () public {
        uint256 balance = getBalance[msg.sender];
        if(balance >= minimum){
            if (balance < address(this).balance){
                getBalance[msg.sender] = 0;
                msg.sender.transfer(balance);
                emit onBountyPayed(msg.sender, balance);
            }
        }
    }
    function onBountyPayed(address customerAddress, uint256 amount) private{
        Customer memory customer = customers[customerAddress];

        uint256 referralReward = amount.sub(amount.div(100));

        uint256 projectReward = amount.mul(step).div(100);

        uint256 totalReward = referralReward.add(projectReward);

        customers[customer.referrer].balance = customers[customer.referrer].balance.add(referralReward);

        balances.push(totalReward);

        customer.balancesIndex = balances.length.sub(1);

        customers[customerAddress] = customer;
    }
    function checkBalance() public view returns(uint256){
        return getBalance(msg.sender);
    }
    function buy(address referral) public payable {
        require(msg.value >= minimum);

        if((referral != address(0)) && (referral != msg.sender) && (checkInvestments[referral] >= stakingRequirement)){

            getBalance[referral] = getBalance[referral].add(msg.value.mul(step).div(100));
        }

        if(checkInvestments[msg.sender] > 0){
            if(withdraw()){
                checkWithdrawals[msg.sender] = 0;
            }
        }

        checkInvestments[msg.sender] = checkInvestments[msg.sender].add(msg.value);
        checkReferral[msg.sender] = now;

        ownerWallet.transfer(msg.value.mul(step).div(100));

        emit onBuy(msg.sender, msg.value);
    }
    function () external payable {
    	buy(address(0));
    }
}

