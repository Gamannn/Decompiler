pragma solidity ^0.4.18;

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

contract Token {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    string public name;
    string public symbol;
    uint public decimals;
    uint public INITIAL_SUPPLY;
    address public owner;
    event Transfer(address indexed _from, address indexed _to, uint _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function balanceOf(address _owner) view public returns (uint256) {
        return balances[_owner];
    }
    function transfer(address _to, uint _value) public {
        _transfer(this, msg.sender, _to, _value);
    }
    function _transfer(address _tokenContract, address _from, address _to, uint _value) internal {
        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        if (balances[_from] > 0) {
            Transfer(_from, _to, _value);
        }
    }
    function transfer(address _to, uint _value, bytes _data) public {
        require(_to != address(0));
        require(_value > 0);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
    }
}

