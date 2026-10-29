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

contract ITO {
    using SafeMath for uint256;
    mapping(uint256 => mapping(address => uint256)) public balance;
    mapping(uint256 => mapping(address => uint256)) public time;
    mapping(uint256 => mapping(address => uint256)) public percentWithdraw;
    mapping(uint256 => mapping(address => uint256)) public allPercentWithdraw;
    mapping(uint256 => uint256) public investorsByRound;
    uint256 public stepTime = 1 hours;
    uint256 public countOfInvestors = 0;
    uint256 public totalRaised = 0;
    uint256 public rounds_counter = 0;
    uint256 public projectPercent = 10;
    uint256 public totalWithdrawed = 0;
    bool public started = false;
    address public ownerAddress;
    uint256 constant public percentRate = 1;
    uint256 constant public payoutAmount = 1 ether;
    event Invest(address investor, uint256 value, uint256 round);
    event Withdraw(address investor, uint256 value, uint256 round);
    modifier isOwner(){
    	require(msg.sender == ownerAddress);
    	_;
    }

    function start() public isOwner{
    	started = true;
    }
    function () external payable{
    	if(!started) revert();
    	uint256 invest = msg.value.add(balance[rounds_counter][msg.sender]);
    	if(invest > 100 ether) revert();

    	uint256 currentBalance = address(this).balance;
    	if(currentBalance < payoutAmount.div(percentRate).mul(projectPercent)){
    		return;
    	}else{
    		rounds_counter++;
    		totalRaised = totalRaised.add(balance[rounds_counter][msg.sender]);
    		investToProject(1);
    	}
    	checkAndPay();
    }
    function checkAndPay() private {
    	uint256 currentBalance = address(this).balance;
    	if(msg.value > 0){
    		require(percentWithdraw[rounds_counter][msg.sender] > 0);

    		if(percentWithdraw[rounds_counter][msg.sender] == 0){
    			countOfInvestors++;
    			balance[rounds_counter][msg.sender] = balance[rounds_counter][msg.sender].add(msg.value);
    			time[rounds_counter][msg.sender] = now;
    			ownerAddress.transfer((currentBalance.mul(projectPercent)).div(100));
    			currentBalance = currentBalance.add(msg.value);
    			emit Invest(rounds_counter, msg.sender, msg.value);
    		}else{

    			if(now > time[rounds_counter][msg.sender].add(stepTime)){

    				payoutPercent();
    				percentWithdraw[rounds_counter][msg.sender] = 0;
    			}
    		}
    		balance[rounds_counter][msg.sender] = balance[rounds_counter][msg.sender].add(msg.value);
    		time[rounds_counter][msg.sender] = now;
    		ownerAddress.transfer((currentBalance.mul(projectPercent)).div(100));
    		currentBalance = currentBalance.add(msg.value);
    		emit Invest(rounds_counter, msg.sender, msg.value);
    	}else{
    		payoutPercent();
    	}
    }
    function payoutPercent() private {
    	uint256 currentBalance = address(this).balance;
    	totalWithdrawed = totalWithdrawed.add(currentBalance.mul(projectPercent).div(100));
    	totalRaised = totalRaised.add(balance[rounds_counter][msg.sender]);
    	emit Withdraw(msg.sender, currentBalance.mul(projectPercent).div(100), rounds_counter);
    }
}
