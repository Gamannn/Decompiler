pragma solidity ^0.4.8;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract CryptoFishing {
    using SafeMath for uint256;
    address lastBonusPlayer;
    uint256 lastBonusAmount;
    address owner;
    event finishFishing(address player, uint256 awardAmount, uint awardType);

    function doFishing(uint poolType) public payable {
        uint256 fee = msg.value;

        require( (poolType == 1 && fee == 0.05 ether)
                  || (poolType == 2 && fee == 0.25 ether)
                  || (poolType == 3 && fee == 0.5 ether)
                  , 'error eth amount');

        uint256 reserveFee = fee.div(20);
        owner.transfer(reserveFee);

        uint256 bonus;
        uint fishId;

        (bonus,fishId) = calcBonus(poolType, fee);

        uint256 nowBalance = address(this).balance;

        uint256 minRemain = uint256(0.1 ether);

        if(bonus + minRemain > nowBalance) {
            if(nowBalance > minRemain) {
                bonus = nowBalance - minRemain;
            } else {
                bonus = 0;
            }
        }

        if(bonus > 0) {
            lastBonusPlayer = msg.sender;
            lastBonusAmount = bonus;
            msg.sender.transfer(bonus);
        }

        emit finishFishing(msg.sender, bonus, fishId);
    }
    function charge() public payable {
    }
    function getLastBonus() public view returns (address, uint256) {
        return (lastBonusPlayer, lastBonusAmount);
    }
}
