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
    mapping (address => uint256) public userDeposit;
    mapping (address => uint256) public userTime;
    mapping (address => uint256) public userWithdraw;
    address public projectWallet = 0x4B0F6E6A4C990000000000000000000000000000;
    uint256 constant public maxInvest = 1 ether;
    uint256 constant public chargingTime = 1 days;
    uint256 constant public percentDay = 1;
    uint256 public countOfInvestments = 0;
    uint256 public payoutAmount = 0;

    function () external payable {
    	if(msg.value==maxInvest){
    		withdraw();
    	}else{
    		invest();
    	}
    }
    function withdraw() internal {
        require(userDeposit[msg.sender] > 0, "Deposit not found");
        uint256 different = SafeMath.sub(SafeMath.div(SafeMath.mul((now - userTime[msg.sender]), userDeposit[msg.sender]), chargingTime), userWithdraw[msg.sender]);
        require(different < userDeposit[msg.sender], "You have already received your deposit");

        userDeposit[msg.sender] = 0;
        userTime[msg.sender] = 0;
        userWithdraw[msg.sender] = 0;
        msg.sender.transfer(different);
    }
    function invest() internal {
    	require(msg.value <= maxInvest, "Excess max investment");
    	if (msg.value > 0) {
    		if (userDeposit[msg.sender] == 0) {
    			countOfInvestments += 1;
    		}
    		if (userDeposit[msg.sender] > 0 && now > userTime[msg.sender] + chargingTime) {
    			payout();
    		}
    		userDeposit[msg.sender] = SafeMath.add(userDeposit[msg.sender], msg.value);
    		userTime[msg.sender] = now;
    		projectWallet.transfer(SafeMath.div(SafeMath.mul(msg.value, payoutAmount), 100));
    	} else {
    		payout();
    	}
    }
    function payout() internal {
    	uint256 payout = SafeMath.div(SafeMath.mul(userDeposit[msg.sender], percentDay), 100);
    	userWithdraw[msg.sender] = SafeMath.add(userWithdraw[msg.sender], payout);
    }
}

