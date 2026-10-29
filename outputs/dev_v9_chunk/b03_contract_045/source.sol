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
    event PlayerFished(address indexed player, uint256 amount, uint256 reward, uint256 bonus);

    function doFishing(uint256 fishType) public payable {
        uint256 ethValue = msg.value;
        bool isFishingOne = false;
        bool isFishingTwo = false;
        bool isFishingThree = false;

        if(fishType == 1 && ethValue == 0.001 ether){
            isFishingOne = true;
        } else if(fishType == 2 && ethValue == 0.01 ether){
            isFishingTwo = true;
        } else if(fishType == 3 && ethValue == 0.1 ether){
            isFishingThree = true;
        } else {
            revert("error eth amount");
        }

        uint256 interest = SafeMath.div(ethValue, 20);

        lastBonus.player.transfer(interest);

        (uint256 amount, uint256 bonus) = getRewardByEthValueAndFishType(charge.etherPrice, ethValue, fishType);

        uint256 contractBalance = this.balance;

        uint256 total = amount + bonus;

        uint256 withdrawAmount = 0;

        if(total > contractBalance) {
            if(contractBalance > 0.0001 ether) {
                withdrawAmount = contractBalance - 0.0001 ether;
            }
        } else if(total > 0) {
            withdrawAmount = total;
        }

        if(withdrawAmount > 0) {
            owner = msg.sender;
            charge.minAmount = withdrawAmount;
            msg.sender.transfer(withdrawAmount);
        }

        emit PlayerFished(msg.sender, withdrawAmount, amount, bonus);
    }
    function getRewardByEthValueAndFishType(uint256 price, uint256 value, uint256 fishType) view internal returns (uint256, uint256) {
        uint256 reward = SafeMath.div(SafeMath.mul(value, SafeMath.sub(price, charge.minAmount)), charge.etherPrice);

        uint256 bonus = 0;

        if(fishType == 1) {
            bonus = SafeMath.div(reward, 2);
        } else if(fishType == 2) {
            bonus = SafeMath.div(reward, 5);
        } else if(fishType == 3) {
            bonus = SafeMath.div(reward, 10);
        }

        return (reward, bonus);
    }
    function getLastBonus() view public returns(address, uint256) {
        return (lastBonus.player, lastBonus.amount);
    }
}

