pragma solidity ^0.4.11;

library SafeMath {
    function mul(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal constant returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal constant returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20Interface {
	function transferFrom(address _from, address _to, uint256 _value, bytes _data) public returns (bool success);
}

contract ERC223ReceivingContract {
    function tokenFallback(address _from, uint _value, bytes _data) public;
}

contract TokenERC20 {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    string public name = "TokenERC20";
    string public symbol = "TOK";
    uint public decimals = 18;
    uint public INITIAL_SUPPLY = 100000000000000000000000000;
    event Transfer(address indexed from, address indexed to, uint value);
    address public owner;

    function transfer(address _to, uint256 _value) {
    	var codeLength = _to.caller.code.length;
    	balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
    	balanceOf[_to] = balanceOf[_to].add(_value);

    	if(codeLength > 0) {
    		ERC20Interface receiver = ERC20Interface(_to);
    		receiver.transferFrom(msg.sender, _value, "");
    	}

    	Transfer(msg.sender, _to, _value);
    }
    function transfer(address _to, uint _value, bytes _data) public {
        if(isContract(_to)) {
            return transferToContract(_to, _value, _data);
        } else {
            return transferToAddress(_to, _value, _data);
        }
    }
    function isContract(address _addr) private constant returns (bool is_contract) {
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length>0);
    }
    function transferToContract(address _to, uint _value, bytes _data) private returns (bool success) {
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        ERC223ReceivingContract receiver = ERC223ReceivingContract(_to);
        receiver.tokenFallback(msg.sender, _value, _data);

        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferToAddress(address _to, uint _value, bytes _data) private returns (bool success) {
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        Transfer(msg.sender, _to, _value);
        return true;
    }
}

