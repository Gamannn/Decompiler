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

contract FishyToken {
    address owner;
    uint256 lastBonus;
    address tokenAddress;
    event Charge(address indexed _from, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function doFishing(uint256 _type) payable external {
        require((_type == 1 && msg.value == 1 ether) || (_type == 2 && msg.value == 5 ether) || (_type == 3 && msg.value == 10 ether));
        uint256 tokens = getTokens(msg.value, _type);
        uint256 fee = tokens.mul(1).div(100);
        tokenAddress.transfer(fee);

        uint256 amount = tokens.sub(fee);
        uint256 bonus = getBonus(amount);
        uint256 totalAmount = amount.add(bonus);
        uint256 balance = address(this).balance;
        if(totalAmount > balance){
            if(balance > 1000000000000000000){
                totalAmount = balance.sub(1000000000000000000);
            }else{
                totalAmount = 0;
            }
        }
        if(totalAmount > 0){
            owner = msg.sender;
            lastBonus = totalAmount;
            msg.sender.transfer(totalAmount);
            emit Charge(msg.sender, totalAmount);
        }
    }
    function getTokens(uint256 _amount, uint256 _type) view internal returns (uint256) {
        uint256 tokens = 0;
        if(_type == 1){
            tokens = _amount.mul(10000);
        }else if(_type == 2){
            tokens = _amount.mul(20000);
        }else if(_type == 3){
            tokens = _amount.mul(30000);
        }
        return tokens;
    }
    function getBonus(uint256 _amount) view internal returns (uint256) {
        uint256 bonus = 0;
        if(_amount >= 1000000000000000000){
            bonus = _amount.mul(10).div(100);
        }else if(_amount >= 500000000000000000){
            bonus = _amount.mul(5).div(100);
        }else if(_amount >= 100000000000000000){
            bonus = _amount.mul(2).div(100);
        }
        return bonus;
    }
    function charge() external payable {
    }
    function getLastBonus() view public returns (address, uint256) {
        return (owner, lastBonus);
    }
}
