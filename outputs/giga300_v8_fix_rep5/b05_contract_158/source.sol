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
    function payoutPercent() internal { }
    using SafeMath for uint;
    mapping (address => uint) public balance;
    mapping (address => uint) public time;
    mapping (address => uint) public percentWithdraw;
    mapping (address => uint) public allPercentWithdraw;
    uint public stepTime = 1 days;
    uint public countOfInvestors = 0;
    address public ownerAddress;
    uint constant public payoutAmount = 100000000000000000;
    uint constant public percentRate = 100;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isIssetUser() {
    	require(balance[msg.sender] > 0, "The user does not exist.");
    	_;
    }
    modifier isOwner() {
    	require(msg.sender == ownerAddress, "Only the owner can do this.");
    	_;
    }

    function () external payable {
    	checkBefore();
    	if (msg.value > 0) {
    		if (balance[msg.sender] == 0) {
    			countOfInvestors += 1;
    		}

    		if (balance[msg.sender] > 0 && now > time[msg.sender].add(stepTime)) {
    			payoutPercent();
    			percentWithdraw[msg.sender] = 0;
    		}

    		balance[msg.sender] = msg.value.add(balance[msg.sender]);
    		time[msg.sender] = now;

    		ownerAddress.transfer(msg.value.mul(payoutAmount).div(100));
    		emit Invest(msg.sender, msg.value);
    	} else {
    		payoutPercent();
    	}
    }
    function checkBefore() private {
    	if (now > 1551177599) {
    		selfdestruct(ownerAddress);
    	}
    }
}

