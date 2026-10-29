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

contract FishBank {
    address owner;
    Charge public charge;
    LastBonus public lastBonus;
    struct Charge {
        uint256 price;
        uint256 bonus;
    }
    struct LastBonus {
        address user;
        uint256 time;
    }
    event LogCharge(address indexed user, uint256 value);
    event LogDoFishing(address indexed user, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function doFishing(uint256 typeOfFish) public payable {
        require((typeOfFish == 1 && msg.value == 1 ether) || (typeOfFish == 2 && msg.value == 3 ether) || (typeOfFish == 3 && msg.value == 10 ether));
        uint256 fee = SafeMath.div(msg.value, 20);
        lastBonus.user.transfer(fee);

        (uint256 reward, uint256 newPrice) = getRewardAndNewPrice(typeOfFish, msg.value);
        uint256 balance = this.balance;
        uint256 amountToSend = reward + 10 finney;
        if (amountToSend > balance) {
            if (balance > 10 finney) {
                amountToSend = balance - 10 finney;
            } else {
                amountToSend = 0;
            }
        }

        if (amountToSend > 0) {
            owner = msg.sender;
            charge.price = amountToSend;
            msg.sender.transfer(amountToSend);
        }

        emit LogDoFishing(msg.sender, amountToSend, reward, newPrice);
    }
    function getRewardAndNewPrice(uint256 typeOfFish, uint256 value) internal view returns (uint256, uint256) {
        uint256 reward = 0;
        uint256 newPrice = 0;
        if (typeOfFish == 1) {
            reward = value * 100;
            newPrice = value * 100;
        } else if (typeOfFish == 2) {
            reward = value * 200;
            newPrice = value * 200;
        } else if (typeOfFish == 3) {
            reward = value * 300;
            newPrice = value * 300;
        }
        return (reward, newPrice);
    }
    function getLastBonus()
    public
    view
    returns (address, uint256)
    {
        return (lastBonus.user, lastBonus.time);
    }
}

