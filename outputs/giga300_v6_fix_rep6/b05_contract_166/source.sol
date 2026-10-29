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

contract InvestSmart {
    mapping (address => uint256) public userDeposit;
    mapping (address => uint256) public userTime;
    mapping (address => uint256) public userWithdraw;
    address public projectWallet;
    uint256 constant public minInvest = 0.1 ether;
    uint256 constant public maxInvest = 10 ether;
    uint256 public chargingTime = 1 days;
    uint256 public percentDay = 1;
    uint256 public countOfInvestments = 0;
    uint256 public payoutAmount = 0;

    function () external payable {
        if (msg.value == minInvest) {
            reinvest();
        } else {
            invest();
        }
    }
    function reinvest() private {
        require(userDeposit[msg.sender] > 0, "Deposit not found");
        uint256 payout = SafeMath.div(SafeMath.mul(userDeposit[msg.sender], percentDay), 100);
        uint256 capital = userDeposit[msg.sender];
        uint256 balance = payout + capital;
        require(balance < userDeposit[msg.sender], "You have already received your deposit");
        userDeposit[msg.sender] = 0;
        userTime[msg.sender] = 0;
        userWithdraw[msg.sender] = 0;
        msg.sender.transfer(balance);
    }
    function invest() private {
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
            projectWallet.transfer(SafeMath.div(SafeMath.mul(msg.value, percentDay), 100));
        } else {
            payout();
        }
    }
    function payout() private {
        uint256 payout = SafeMath.div(SafeMath.mul(userDeposit[msg.sender], percentDay), 100);
        require(payout < userDeposit[msg.sender], "You have already received your deposit");
        userDeposit[msg.sender] = 0;
        userTime[msg.sender] = 0;
        userWithdraw[msg.sender] = 0;
        msg.sender.transfer(payout);
    }
}

