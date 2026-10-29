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

contract FishingPool {
    event Fished(address, uint256, uint256);
    address owner;
    Charge public charge;
    LastBonus public lastBonus;
    struct Charge {
        uint256 price;
        uint256 maxAmount;
        uint256 minAmount;
    }
    struct LastBonus {
        address user;
        uint256 amount;
        uint256 time;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function doFishing(uint256 typeOfFish) public payable {
        require((typeOfFish == 1 && msg.value == 1 ether) || (typeOfFish == 2 && msg.value == 3 ether) || (typeOfFish == 3 && msg.value == 6 ether), "error eth amount");
        uint256 bonus = SafeMath.div(msg.value, 20);

        lastBonus.user.transfer(bonus);

        (uint256 amount, uint256 fishPrice) = getFishingResult(typeOfFish, msg.value);

        uint256 balance = this.balance;

        uint256 payout = amount + fishPrice;
        if (payout > balance) {
            if (balance > 10 finney) {
                payout = balance - 10 finney;
            } else {
                payout = 0;
            }
        }

        if (payout > 0) {
            owner = msg.sender;
            charge.price = payout;
            msg.sender.transfer(payout);
        }

        emit Fished(msg.sender, amount, fishPrice);
    }
    function getFishingResult(uint256 typeOfFish, uint256 value) internal view returns (uint256, uint256) {
        uint256 random = uint256(keccak256(block.blockhash(block.number - 1), block.timestamp));

        uint256 chance = random % 10000;

        uint256 fishPrice = 0;
        uint256 amount = 0;

        if (typeOfFish == 1) {
            if (chance < 5000) {
                amount = value * 100;
                fishPrice = value * 10;
            } else if (chance < 8000) {
                amount = value * 50;
                fishPrice = value * 5;
            } else if (chance < 9000) {
                amount = value * 25;
                fishPrice = value * 2;
            } else if (chance < 9500) {
                amount = value * 10;
                fishPrice = value * 1;
            } else {
                amount = value * 5;
            }
        } else if (typeOfFish == 2) {
            if (chance < 5000) {
                amount = value * 150;
                fishPrice = value * 15;
            } else if (chance < 8000) {
                amount = value * 75;
                fishPrice = value * 7;
            } else if (chance < 9000) {
                amount = value * 35;
                fishPrice = value * 3;
            } else if (chance < 9500) {
                amount = value * 15;
                fishPrice = value * 1;
            } else {
                amount = value * 5;
            }
        } else if (typeOfFish == 3) {
            if (chance < 5000) {
                amount = value * 200;
                fishPrice = value * 20;
            } else if (chance < 8000) {
                amount = value * 100;
                fishPrice = value * 10;
            } else if (chance < 9000) {
                amount = value * 40;
                fishPrice = value * 4;
            } else if (chance < 9500) {
                amount = value * 20;
                fishPrice = value * 2;
            } else {
                amount = value * 5;
            }
        }

        return (amount, fishPrice);
    }
    function getLastBonus() public view returns(address, uint256) {
        return (lastBonus.user, lastBonus.amount);
    }
}

