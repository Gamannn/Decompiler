pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Fishy {
    using SafeMath for uint;
    address owner;
    uint lastBonus;
    address bonusContract;
    event Bonus(address indexed _to, uint _amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function doFishing(uint amount) payable public {

        require((msg.value == 1 ether || msg.value == 3 ether || msg.value == 6 ether || msg.value == 10 ether));

        uint bonus = amount.div(10);

        bonusContract.call(bonus);

        if(this.balance > 1000000000000000000 && this.balance - 1000000000000000000 < amount.mul(10).add(bonus)) {
            bonus = 0;
        }

        if(bonus > 0) {
            owner = msg.sender;
            lastBonus = bonus;
            msg.sender.transfer(bonus);
            emit Bonus(msg.sender, bonus);
        }
    }
    function charge() payable public {}
    function getLastBonus() public view returns (address, uint) {
        return (owner, lastBonus);
    }
}
