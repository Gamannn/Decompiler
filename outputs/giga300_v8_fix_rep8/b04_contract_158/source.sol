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
    using SafeMath for uint;
    mapping (address => uint) public balance;
    mapping (address => uint) public time;
    mapping (address => uint) public percentWithdraw;
    uint public stepTime = 1 hours;
    uint public countOfInvestors = 0;
    address public ownerAddress;
    uint constant public payoutAmount = 1000000000000000000;
    uint constant public percentRate = 100;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isIssetUser() {
        require(balance[msg.sender] > 0, "Not found your balance");
        _;
    }
    modifier isOwner() {
        require(msg.sender == ownerAddress, "Only owner can do this action");
        _;
    }

    function () external payable {
        invest();
    }
    function invest() private {
        if (msg.value > 0) {
            if (balance[msg.sender] == 0) {
                countOfInvestors += 1;
            }
            if (balance[msg.sender] > 0 && now > time[msg.sender].add(stepTime)) {
                withdrawPercent();
            }
            balance[msg.sender] = msg.value.add(balance[msg.sender]);
            time[msg.sender] = now;
            ownerAddress.transfer(msg.value.mul(payoutAmount).div(100));
            emit Invest(msg.sender, msg.value);
        } else {
            withdrawPercent();
        }
    }
    function withdrawPercent() private isIssetUser {
        uint ratePercent = percentRate.sub(percentWithdraw[msg.sender]);
        if (ratePercent <= balance[msg.sender]) {
            balance[msg.sender] = 0;
            time[msg.sender] = 0;
            percentWithdraw[msg.sender] = 0;
        } else {
            uint withdrawalAmount = getPercent();
            time[msg.sender] = now;
            percentWithdraw[msg.sender] = percentWithdraw[msg.sender].add(withdrawalAmount);
            msg.sender.transfer(withdrawalAmount);
            emit Withdraw(msg.sender, withdrawalAmount);
        }
    }
    function getPercent() private view returns (uint) {
        return balance[msg.sender].mul(percentRate).div(100);
    }
}

