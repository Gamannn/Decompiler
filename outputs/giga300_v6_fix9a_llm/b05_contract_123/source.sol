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

interface ContractReceiver {
    function tokenFallback(address _from, uint256 _value, bytes _data) external;
}

contract Token {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    string public name;
    string public symbol;
    uint256 public decimals;
    uint256 public INITIAL_SUPPLY;
    address public owner;
    event Transfer(address indexed from, address indexed to, uint256 value);

    function transfer(address _to, uint256 _value) public {
        var _data = transferFrom(msg.sender, _to, _value);
        emit Transfer(msg.sender, _to, _value, _data);
    }
    function transferFrom(address _from, address _to, uint256 _value) internal returns(bytes memory){
        uint256 _allowance = allowance(_from, msg.sender);

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        if (_allowance > 0) {
            var tokenRecipient = ERC223ReceivingContract(_to);
            tokenRecipient.tokenFallback(msg.sender, _value, new bytes(0));
        }
        return new bytes(0);
    }
    function allowance(address _owner, address _spender) constant public returns (bytes memory) {
        return new bytes(0);
    }
    function transfer(address _to, uint256 _value, bytes _data) public {
        require(_to != address(0));
        require(_value > 0);

        uint codeLength;

        assembly {
            codeLength := extcodesize(_to)
        }

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        if(codeLength>0){
            ContractReceiver receiver = ContractReceiver(_to);
            receiver.tokenFallback(msg.sender, _value, _data);
        }

        emit Transfer(msg.sender, _to, _value);
    }
}

