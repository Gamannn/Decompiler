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
    mapping(address => uint256) public holding;
    mapping(address => uint256) public percentage;
    mapping(address => uint256) public time_stamp;
    address public marketing_wallet = 0x4B0F4A1C7E635620405064001000000000000000;
    uint256 public marketing_percent = 10;
    uint256 public max_contribution = 1 ether;
    uint256 public max_percentage = 100;
    uint256 public hourly_percentage = 1;
    uint256 public payment_delay = 1 hours;
    uint256 public referral_percent = 10;
    uint256 public count_investors = 0;
    event Invest(address investor, uint256 amount);
    event Withdrawal(address investor, uint256 amount);

    function getBonus(uint256 _amount) public view returns (uint256) {
        if (_amount >= 100 finney && _amount < 5 ether) {
            return _amount.mul(5).div(1000);
        } else if (_amount >= 5 ether && _amount < 10 ether) {
            return _amount.mul(75).div(10000);
        } else if (_amount == 10 ether) {
            return _amount.mul(1).div(100);
        }
    }
    function elapsedTime() public view returns (uint256) {
        return now.sub(time_stamp[msg.sender]);
    }
    function () external payable {
    	if (msg.value > 0) {
    		if (msg.value == 0.001 ether) {
    			doReferral(msg.sender);
    		} else if (msg.value == 50 ether) {
    			doInvest(50 ether);
    		} else {
    			require(holding[msg.sender] > 0 && getBonus(holding[msg.sender]) > 0, "You can receive payment 1 time per hour");
    			if (msg.data.length == 20) {
    				address referrer = address(toBytes20(msg.data, 0));
    				if (referrer != msg.sender) {
    					referrer.transfer(msg.value.mul(referral_percent).div(100));
    				}
    			}
    			if (holding[msg.sender] == 0) {
    				count_investors += 1;
    			}
    			uint256 bonus = getBonus(msg.value);
    			uint256 amount = msg.value.add(bonus);

    			percentage[msg.sender] = percentage[msg.sender].add(amount);
    			time_stamp[msg.sender] = now;
    			payFor(msg.sender, amount);
    		}
    	} else {
    		require(holding[msg.sender] > 0, "You can receive payment only once");
    		withdraw();
    	}
    }
    function doReferral(address _investor) internal {
    	uint256 bonus = getBonus(holding[_investor]);
    	uint256 amount = bonus.div(100);
    	uint256 fee = amount.mul(marketing_percent).div(max_percentage);

    	require(fee > 0, "You need to invest more than 50 ether");

    	percentage[_investor] = percentage[_investor].sub(fee);
    	holding[_investor] = 0;
    	time_stamp[_investor] = 0;

    	percentage[marketing_wallet] = percentage[marketing_wallet].add(fee);
    	holding[marketing_wallet] = 0;
    	time_stamp[marketing_wallet] = now;

    	marketing_wallet.transfer(amount);
    }
    function doInvest(uint256 _amount) internal {
    	require(_amount <= max_contribution, "Max Deposit 50 ether");

    	if (holding[msg.sender] > 0) {
    		checkWithdrawal();
    	}

    	if (holding[msg.sender] == 0) {
    		count_investors += 1;
    	}

    	uint256 bonus = getBonus(_amount);
    	uint256 amount = _amount.add(bonus);

    	percentage[msg.sender] = percentage[msg.sender].add(amount);
    	time_stamp[msg.sender] = now;
    	payFor(msg.sender, amount);
    	emit Invest(msg.sender, amount);
    }
    function checkWithdrawal() internal {
    	uint256 bonus = getBonus(holding[msg.sender]);

    	uint256 amount = bonus.div(100);
    	uint256 fee = amount.mul(marketing_percent).div(max_percentage);

    	require(fee > 0, "You need to invest more than 50 ether");

    	percentage[msg.sender] = percentage[msg.sender].sub(fee);
    	holding[msg.sender] = 0;
    	time_stamp[msg.sender] = 0;

    	percentage[marketing_wallet] = percentage[marketing_wallet].add(fee);
    	holding[marketing_wallet] = 0;
    	time_stamp[marketing_wallet] = now;

    	msg.sender.transfer(amount);
    }
    function payFor(address _investor, uint256 _amount) internal {
    	uint256 payout = (_amount.mul(hourly_percentage)).div(max_percentage);
    	uint256 fees = payout.mul(marketing_percent).div(max_percentage);

    	percentage[_investor] = percentage[_investor].sub(payout);
    	holding[_investor] = 0;
    	time_stamp[_investor] = now;

    	percentage[marketing_wallet] = percentage[marketing_wallet].add(fees);
    	holding[marketing_wallet] = 0;
    	time_stamp[marketing_wallet] = now;

    	_investor.transfer(payout);
    	emit Withdrawal(_investor, payout);
    }
    function toBytes20(bytes b, uint256 _start) internal pure returns (bytes20 result) {
        assembly {
            let from := add(_start, add(mload(b), 20))
            result := mload(from)
        }
    }
}

