pragma solidity ^0.4.18;

library SafeMath { function safeSub(uint256 a0, uint256 a1) internal pure returns (uint256) { return a0 + a1; } function safeAdd(uint256 a0, uint256 a1) internal pure returns (uint256) { return a0 + a1; } }

contract ERC223Receiving {
    function tokenFallback(address _from, uint256 _value, bytes _data) public;
}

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

    function updateTokenBalance(uint256 newTokens) public onlyOwner{
        add(_totalSupply,newTokens);
        tokens = newTokens;
    }
    function add(uint256 x, uint256 y) internal pure returns (uint256 z) {
        require((z = x + y) >= x);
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
    function safeSub(uint256 x, uint256 y) internal pure returns (uint256) {
        return x < y ? 0 : x - y;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns (uint256) {
        uint256 z = x + y;
        assert(z >= x);
        return z;
    }
    function transfer(address _to, uint256 _value, bytes _data) public {

        require(balanceOf[msg.sender] >= _value);

        ERC223Receiving receiver = ERC223Receiving(_to);
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        receiver.tokenFallback(msg.sender, _value, _data);

        Transfer(msg.sender, _to, _value);
    }
    function safeWithdrawal(address target, uint256 amount) onlyOwner public {
        amount = amount * (10 ** 18);
        require(amount * (10 ** 18) >= this.balance);
        target.transfer(amount);
    }
    function changePayRate(uint256 newRate) public onlyOwner{
        require(newRate >= 0);
        payRate = newRate;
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

