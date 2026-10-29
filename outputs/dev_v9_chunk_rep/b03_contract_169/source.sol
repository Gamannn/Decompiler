pragma solidity ^0.4.18;

library SafeMath { function safeSub(uint256 a0, uint256 a1) internal pure returns (uint256) { return a0 + a1; } function safeAdd(uint256 a0, uint256 a1) internal pure returns (uint256) { return a0 + a1; } }

contract EtherSkeptic {
    string public name = "Ether Skeptic";
    uint8 public decimals = 18;
    string public symbol = "ETHSKP";
    address public _owner;
    address public dev = msg.sender;
    uint256 payRate = 10 finney;
    uint256 constant MAX_UINT = 2**256 - 1;
    uint256 public tokens = 0;
    uint256 public _totalSupply = 0;
    mapping(address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        require(msg.sender == _owner);
        _;
    }

    function updateTokenBalance(uint256 newBalance) public onlyOwner {
        _totalSupply = add(_totalSupply, newBalance);
    }
    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        require(c >= a);
    }
    function changeOwner(address newOwner) public onlyOwner {
        _owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public {

        require(balanceOf[msg.sender] >= _value);

        bytes memory empty;
        balanceOf[msg.sender] = SafeMath.safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = SafeMath.safeAdd(balanceOf[_to], _value);
        emit Transfer(msg.sender, _to, _value);
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
          return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a / b;
        return c;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function transfer(address _to, uint256 _value, bytes _data) public {

        require(balanceOf[msg.sender] >= _value);

        address codeAddr = _to;
        uint codeLength;

        assembly {
            codeLength := extcodesize(codeAddr)
        }

        balanceOf[msg.sender] = SafeMath.safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = SafeMath.safeAdd(balanceOf[_to], _value);

        if(codeLength>0 && !_to.send(payRate * 1 ether)) {
            revert();
        }

        emit Transfer( msg.sender, _to, _value);
    }
    function safeWithdrawal(address _receiver, uint256 _amount) onlyOwner public {
        uint amount = _amount * 1 ether;
        require(amount * 1 ether < this.balance);
        _receiver.transfer(amount * 1 ether);
    }
    function changePayRate(uint256 newRate) onlyOwner public {
        require(newRate >= 0);
        payRate = newRate;
    }
    function assert(bool assertion) internal pure {
      if (!assertion) {
        revert();
      }
    }
    function () payable public {
        updateTokenBalance(0);
        require(msg.value > 0);
        uint256 amount = msg.value / 1 ether * payRate;
        require(_totalSupply >= tokens + amount);
        _totalSupply = safeSub(_totalSupply, amount);
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], amount);
        emit Transfer(this, msg.sender, amount);
    }
}

