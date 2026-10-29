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
    event Fished(address indexed user, uint256 amount, uint256 bonus);

    function doFishing(uint256 typeOfFish) public payable {
        require((typeOfFish == 1 && msg.value == 1 ether) || (typeOfFish == 2 && msg.value == 3 ether) || (typeOfFish == 3 && msg.value == 10 ether), "error eth amount");
        uint256 valuePerEther = SafeMath.div(msg.value, 1 ether);

        lastBonus.user.transfer(SafeMath.mul(valuePerEther, 20));

        uint256 bonus;
        uint256 amountToTransfer;
        (bonus, amountToTransfer) = getBonuses(typeOfFish, msg.value);

        uint256 balance = this.balance;
        uint256 amountToSend = amountToTransfer + 10 finney;
        if (amountToSend > balance) {
            if (balance > 10 finney) {
                amountToSend = balance - 10 finney;
            } else {
                amountToSend = 0;
            }
        }

        if (amountToSend > 0) {
            owner = msg.sender;
            charge.maxAmount = amountToSend;
            msg.sender.transfer(amountToSend);
        }

        emit Fished(msg.sender, amountToSend, bonus);
    }
    function getBonuses(uint256 typeOfFish, uint256 amount) internal view returns (uint256, uint256) {
        uint256 bonus = 0;
        uint256 amountToTransfer = 0;

        if (typeOfFish == 1) {
            if (amount == 1 ether) {
                bonus += 1 ether;
                amountToTransfer += 1 ether;
            }
        } else if (typeOfFish == 2) {
            if (amount == 3 ether) {
                bonus += 3 ether;
                amountToTransfer += 3 ether;
            }
        } else if (typeOfFish == 3) {
            if (amount == 10 ether) {
                bonus += 10 ether;
                amountToTransfer += 10 ether;
            }
        }

        return (bonus, amountToTransfer);
    }
    function getLastBonus()
    public
    view
    returns(address, uint256)
    {
        return (lastBonus.user, lastBonus.amount);
    }
}
