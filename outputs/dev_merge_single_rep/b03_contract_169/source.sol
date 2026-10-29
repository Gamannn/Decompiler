pragma solidity ^0.4.18;

contract PayingForGas {
    function paymentForGas(address _from, uint256 _value) returns (bool success);
}

contract ContractReceiver {

    struct TKN {
        address sender;
        uint value;
        bytes data;
        bytes4 sig;
    }

    function tokenFallback(address _from, uint _value, bytes _data) public pure {
      TKN memory tkn;
      tkn.sender = _from;
      tkn.value = _value;
      tkn.data = _data;
      uint32 u = uint32(_data[3]) + (uint32(_data[2]) << 8) + (uint32(_data[1]) << 16) + (uint32(_data[0]) << 24);
      tkn.sig = bytes4(u);

    }
}

library SafeMath {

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

    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }

    function max64(uint64 a, uint64 b) internal pure returns (uint64) {
        return a >= b ? a : b;
    }

    function min64(uint64 a, uint64 b) internal pure returns (uint64) {
        return a < b ? a : b;
    }

    function max256(uint256 a, uint256 b) internal pure returns (uint256) {
        return a >= b ? a : b;
    }

    function min256(uint256 a, uint256 b) internal pure returns (uint256) {
        return a < b ? a : b;
    }
}

contract EtherToken {
    string public name = "Ether Token";
    uint8 public decimals = 0;
    string public symbol = "ETH";
    address public _owner;
    address public dev;
    uint256 constant private MAX_UINT256 =
    0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF;
    uint256 public _totalSupply = 0;
    uint256 public tokens = 0;
    mapping (address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyPayloadSize(uint numwords) {
        assert(msg.data.length == numwords * 32 + 4);
        _;
    }
    modifier onlyOwner {
        require(msg.sender == _owner);
        _;
    }

    function updateTokenBalance(uint256 newTokens) public onlyOwner {
        tokens += newTokens;
    }
    function changeOwner(address newOwner) public onlyOwner {
        _owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public {

        require(balanceOf[msg.sender] >= _value);

        bytes memory empty;
        uint codeLength;
        assembly {
            codeLength := extcodesize(_to)
        }

        balanceOf[msg.sender] = SafeMath.safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = SafeMath.safeAdd(balanceOf[_to], _value);

        if(codeLength > 0) {
            PayingForGas receiver = PayingForGas(_to);
            receiver.paymentForGas.value(_value)(msg.sender, _value);
        }

        Transfer(msg.sender, _to, _value);
    }
    function safeSub(uint256 x, uint256 y) constant internal returns (uint256 z) {
        if (x < y) assert(false);
        return x - y;
    }
    function safeAdd(uint256 x, uint256 y) constant internal returns (uint256 z) {
        if (x > MAX_UINT256 - y) assert(false);
        return x + y;
    }
    function transfer(address _to, uint256 _value, bytes _data) public {
        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] = sub(balanceOf[msg.sender], _value);
        balanceOf[_to] = add(balanceOf[_to], _value);

        ContractReceiver receiver = ContractReceiver(_to);
        receiver.tokenFallback(msg.sender, _value, _data);

        Transfer(msg.sender, _to, _value);
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        SafeMath.safeSub(a, b);
    }
    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        SafeMath.safeAdd(a, b);
    }
    function safeWithdrawal(address target, uint256 amount) onlyOwner public {

        uint256 weiAmount = amount * 1 ether;

        require(weiAmount >= this.balance);

        target.transfer(weiAmount);
    }
    function changePayRate(uint256 _pay) public onlyOwner {
        require(_pay >= 0);
        _totalSupply = _pay;
    }
    function () payable public {
        createTokens();
        require(msg.value > 0);
        tokens = msg.value / 1 ether;
        uint256 tokenAmount = tokens * _totalSupply;
        require(balanceOf[msg.sender] >= tokenAmount);
        balanceOf[msg.sender] = sub(balanceOf[msg.sender], tokenAmount);
        balanceOf[this] = add(balanceOf[this], tokenAmount);
        Transfer(this, msg.sender, tokens);
    }
    function createTokens() internal returns (bytes32) {

        return keccak256(0);
    }
}

