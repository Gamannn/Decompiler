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

contract EtherBank {
    address owner;
    Charge public charge;
    LastBonus public lastBonus;
    struct Charge {
        uint256 etherPrice;
        uint256 minAmount;
        uint256 maxAmount;
        uint256 interestRate;
    }
    struct LastBonus {
        address player;
        uint256 timestamp;
        uint256 amount;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    event PlayerGotBonus(address indexed player, uint256 amount, uint256 payout);

    function doFishing(uint256 mode) public payable {
        require(mode == 1 && msg.value == 0.001 ether ||
               mode == 2 && msg.value == 0.01 ether ||
               mode == 3 && msg.value == 0.1 ether,
               "error eth amount");

        uint256 fishPrice = SafeMath.div(msg.value, 20);

        lastBonus.player.transfer(fishPrice);
        (uint256 payout, uint256 bonus) = calcPayout(msg.value, mode);
        uint256 contractBalance = this.balance;

        uint256 withdrawAmount = 0;
        if (payout + 0.0001 ether > contractBalance) {
            withdrawAmount = contractBalance > 0.0001 ether ? contractBalance - 0.0001 ether : 0;
        } else if (withdrawAmount > 0) {
            withdrawAmount = payout;
        }

        if (withdrawAmount > 0) {
            owner = msg.sender;
            charge = withdrawAmount;
            msg.sender.transfer(withdrawAmount);
        }

        emit PlayerGotBonus(
            msg.sender,
            withdrawAmount,
            payout
        );
    }
    function calcPayout(uint256 value, uint256 mode) internal view returns (uint256, uint256) {
        uint256 payout = 0;
        uint256 bonus = 0;

        if (mode == 1) {
            payout = SafeMath.mul(value, 1000);
            bonus = SafeMath.mul(value, 100);
        } else if (mode == 2) {
            payout = SafeMath.mul(value, 100);
            bonus = SafeMath.mul(value, 10);
        } else if (mode == 3) {
            payout = SafeMath.mul(value, 10);
            bonus = SafeMath.mul(value, 1);
        }

        return (payout, bonus);
    }
    function getLastBonus()
    public
    view
    returns(address, uint256)
    {
        return (lastBonus.player, lastBonus.amount);
    }
}

