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

contract SuperToken {
    using SafeMath for uint256;
    mapping(address => uint256) balances;
    string public constant name = "SuperToken";
    string public constant symbol = "STK";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyPayloadSize(uint size) {
       require(msg.data.length >= size + 4);
       _;
    }

    function burn(uint256 amount) public onlyPayloadSize(2 * 32) returns (bool success) {
        require(balances[msg.sender] >= amount);

        balances[msg.sender] -= amount;
        totalSupply -= amount;
        return true;
    }
    function balanceOf(address who) public view returns (uint256) {
        return balances[who];
    }
    function mint(uint256 amount) public payable {
        require(msg.value >= totalSupply.mul(amount));
        totalSupply += amount;
        balances[msg.sender] += amount;
    }
    function transfer(address _to, uint256 _value) public onlyPayloadSize(2 * 32) returns (bool success) {
        require(balances[msg.sender] >= _value);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
}

