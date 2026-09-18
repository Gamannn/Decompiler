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

contract FishingClub {
    address private _owner;
    uint private _lastBonus;
    address private _bank;
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }

    function doFishing(uint typeOfFish) external payable {
        require((typeOfFish == 1 && msg.value == 10 finney) || (typeOfFish == 2 && msg.value == 5 ether) || (typeOfFish == 3 && msg.value == 10 ether));
        uint fishPrice = SafeMath.div(msg.value, 10);

        _bank.transfer(fishPrice);

        uint bonus = getBonus(msg.value, typeOfFish);

        uint total = SafeMath.add(_lastBonus, bonus);

        if (total > address(this).balance) {
            total = _lastBonus;
        } else {
            _lastBonus = total;
        }

        if (total > 0) {
            _owner = msg.sender;
            _lastBonus = total;
            msg.sender.transfer(total);
        }

        emit FishCaught(msg.sender, total, fishPrice);
    }
    function charge() external payable onlyOwner {}
    function getLastBonus() external view returns (address, uint) {
        return (_owner, _lastBonus);
    }
}
