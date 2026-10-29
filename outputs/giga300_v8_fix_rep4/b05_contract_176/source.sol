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

contract EasyInvestForever {
    using SafeMath for uint256;
    mapping(address => uint256) public balance;
    mapping(address => uint256) public time;
    mapping(address => uint256) public percentWithdraw;
    mapping(address => uint256) public allPercentWithdraw;
    uint256 public stepTime = 1 minutes;
    uint256 public countOfInvestors = 0;
    address public ownerAddress;
    uint256 constant public payoutAmount = 1000000000000000000;
    uint256 constant public percentRate = 100;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isIssetUser() {
    	require(balance[msg.sender] > 0, "The user does not exist.");
    	_;
    }
    modifier onlyOwner(){
        require(msg.sender == ownerAddress, "Only the owner can do this.");
        _;
    }

    function () external payable {
    	checkBefore();
    	if (msg.value > 0) {
    		checkAndPay();
    		balance[msg.sender] = balance[msg.sender].add(msg.value);
    		time[msg.sender] = block.timestamp;
    		uint256 fee = msg.value.mul(1).div(100);
    		ownerAddress.transfer(fee);
    		emit Invest(msg.sender, msg.value);
    	} else {
    		checkAndPay();
    	}
    }
    function checkBefore() private {
    	if (balance[msg.sender] == 0) {
    		countOfInvestors++;
    	}
    }
    function checkAndPay() private {
    	payout();
    	if (balance[msg.sender] > 0) {
    		percentWithdraw[msg.sender] = 0;
    	}
    }
    function payout() private {
    	require(balance[msg.sender] > 0, "Address not found");
    	require(block.timestamp > time[msg.sender].add(stepTime), "Too fast pay out request");

    	if (allPercentWithdraw[msg.sender].mul(percentRate) <= balance[msg.sender].mul(2)) {
    		balance[msg.sender] = 0;
    		time[msg.sender] = 0;
    		percentWithdraw[msg.sender] = 0;
    		return;
    	}

    	uint256 pay = payoutAmount;
    	allPercentWithdraw[msg.sender] = allPercentWithdraw[msg.sender].add(pay);
    	percentWithdraw[msg.sender] = percentWithdraw[msg.sender].add(pay);

    	msg.sender.transfer(pay);
    	emit Withdraw(msg.sender, pay);
    }
}

