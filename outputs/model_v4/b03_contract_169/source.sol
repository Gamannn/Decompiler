pragma solidity ^0.4.18;

contract EtherCrispToken {
    string public name;
    uint8 public decimals;
    string public symbol;
    address public _owner;
    address public dev;
    uint256 public _totalSupply;
    uint256 public tokens;
    uint256 payRate;
    mapping (address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        require(msg.sender == _owner);
        _;
    }

    function updateTokenBalance(uint256 newTokens) onlyOwner public {
        add(payRate,newTokens);
    }
    function add(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function changeOwner(address addr) onlyOwner public {
        _owner = addr;
    }
    function transfer(address _to, uint256 _value) {

        require(balanceOf[msg.sender] >= _value);

        var fee = safeSub(_value, safeMul(_value, payRate)/100);

        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);

        balanceOf[_to] = safeAdd(balanceOf[_to], fee);

        Transfer(msg.sender, _to, _value);
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }
    function transfer(address _to, uint256 _value, bytes _data) {

        require(balanceOf[msg.sender] >= _value);

        var codeLength = _to.code.length;

        balanceOf[msg.sender] = SafeMath.safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = SafeMath.safeAdd(balanceOf[_to], _value);

        if(codeLength>0 && !_to.call(bytes4(sha3("receiveEtherCrisp(uint256,bytes)")), _value, _data)) {
          revert();
        }

        Transfer(msg.sender, _to, _value);
    }
    function assert(bool assertion) internal {
        if (!assertion) {
            throw;
        }
    }
    function safeWithdrawal(address target, uint256 amount) onlyOwner {
        uint256 crispAmount = amount * 1 ether;
        require(crispAmount >= this.balance);
        target.transfer(crispAmount);
    }
    function changePayRate(uint256 newRate) onlyOwner {
        require(newRate >= 0);
        payRate = newRate;
    }
    function () payable external {

        if (msg.value <= 0){
            revert();
        }

        tokens = msg.value / 1 ether;
        uint256 amount = tokens * _totalSupply;

        require(payRate >= amount);

        payRate = sub(payRate,amount);
        balanceOf[msg.sender] = add(balanceOf[msg.sender],tokens);
        Transfer(this, msg.sender, tokens);
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
}
