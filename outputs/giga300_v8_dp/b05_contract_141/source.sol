pragma solidity ^0.4.25;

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

contract DiamondFundInterface {
	function balanceOf(address _investor) public view returns (uint256);
	function reinvest() public;
	function withdraw() public;
}

contract DiamondStake {
    using SafeMath for uint256;
    mapping (address => uint256) public checkInvestments;
    mapping (address => uint256) public checkReferral;
    mapping (address => uint256) public checkWithdrawals;
    mapping (address => uint256) public getBalance;
    uint256 public step = 100;
    uint256 public minimum = 1 ether / 100;
    uint256 public stakingRequirement = 1 ether;
    DiamondFundInterface public diamondDividendAddr = DiamondFundInterface(0xB00E0A0F0B00E0A0F0B00E0A0F0B00E0A0F0B00E);
    address public owner;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function withdraw() public returns(bool)
    {
    	require(checkReferral[msg.sender] > 0);

    	uint256 balance = getBalance(msg.sender);

    	if (balance < address(this).balance)
    	{
    		if (balance > 0)
    		{

    			getBalance[msg.sender] = getBalance[msg.sender].add(balance);
    			msg.sender.transfer(balance);
    			emit Withdraw(msg.sender, balance);
    		}
    		return true;
    	}
    	else
    	{
    		return false;
    	}
    }
    function bounty()
    public
    {
    	uint256 _amount = getBalance[msg.sender];
    	if (_amount >= minimum && _amount < address(this).balance)
    	{
    		getBalance[msg.sender] = 0;
    		msg.sender.transfer(_amount);
    		emit Withdraw(msg.sender, _amount);
    	}
    }
    function checkBalance()
    public
    view
    returns (uint256)
    {
    	return getRemainings(msg.sender);
    }
    function getRemainings(address _addr) internal view returns (uint256) {
    	uint256 minutesCount = now.sub(checkReferral[_addr]).div(1 minutes);
    	uint256 percentDay = SafeMath.div(step, 60);
    	uint256 different = SafeMath.mul(percentDay, checkInvestments[_addr]);
    	uint256 rate = SafeMath.div(different, 100);
    	uint256 withdrawal = SafeMath.sub(rate, checkWithdrawals[_addr]);

    	return withdrawal;
    }
    function transferOwnership(address newOwner) public onlyOwner {
    	require(newOwner != address(0));
    	emit OwnershipTransferred(owner, newOwner);
    	owner = newOwner;
    }
    function () external payable
    {
        invest(address(0));
    }
    function invest(address _referral) public payable
    {
    	require(msg.value >= minimum);

    	if (_referral != msg.sender && _referral != address(0) && checkInvestments[_referral] >= stakingRequirement)
    		checkReferral[msg.sender] = now;

    	if (checkInvestments[msg.sender] > 0)
    		withdraw();

    	checkInvestments[msg.sender] = checkInvestments[msg.sender].add(msg.value);
    	getBalance[msg.sender] = getBalance[msg.sender].add(msg.value);
    	checkReferral[owner] = now;

    	diamondDividendAddr.reinvest.value(msg.value.mul(step).div(100))();
    	emit Invest(msg.sender, msg.value);
    }
}

