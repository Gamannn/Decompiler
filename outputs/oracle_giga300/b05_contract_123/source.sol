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

contract ERC223ReceivingContract {
    function tokenFallback(address _from, uint _value, bytes _data);
}

contract Doge2Token {
    using SafeMath for uint;
    uint public totalSupply;
    mapping(address => uint) balances;
    string public name = "Doge2 Token";
    string public symbol = "DOGE2";
    uint256 public decimals = 8;
    uint256 public INITIAL_SUPPLY = 200000000000000;
    address public owner;
    event Transfer(address indexed from, address indexed to, uint value, bytes indexed data);
    event Buy(address indexed participant, uint tokens, uint eth);

    function balanceOf(address _owner) constant returns (uint balance) {
        return balances[_owner];
    }
    function transfer(address to, uint value) {
        uint codeLength;

        assembly {

            codeLength := extcodesize(to)
        }

        balances[msg.sender] = balances[msg.sender].sub(value);
        balances[to] = balances[to].add(value);
        if(codeLength>0) {
            ERC223ReceivingContract receiver = ERC223ReceivingContract(to);
            bytes memory empty;
            receiver.tokenFallback(msg.sender, value, empty);
        }
        Transfer(msg.sender, to, value, empty);
    }
    function transfer(address to, uint value, bytes data) {

        uint codeLength;

        assembly {

            codeLength := extcodesize(to)
        }

        balances[msg.sender] = balances[msg.sender].sub(value);
        balances[to] = balances[to].add(value);
        if(codeLength>0) {
            ERC223ReceivingContract receiver = ERC223ReceivingContract(to);
            receiver.tokenFallback(msg.sender, value, data);
        }
        Transfer(msg.sender, to, value, data);
    }
}

