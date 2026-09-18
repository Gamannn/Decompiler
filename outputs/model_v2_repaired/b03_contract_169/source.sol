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

contract Token {
    using SafeMath for uint256;
    string public name;
    uint8 public decimals;
    string public symbol;
    address public _owner;
    address public dev;
    uint256 public _totalSupply;
    uint256 public tokens;
    mapping(address => uint256) balances;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyPayloadSize(uint size) {
        require(msg.data.length >= size + 4);
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function updateTokenBalance(uint256 amount) external onlyOwner {
        tokens += amount;
    }
    function changeOwner(address newOwner) external onlyOwner {
        _owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(balances[msg.sender] >= _value);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function transfer(address _to, uint256 _value, bytes _data) public payable onlyPayloadSize(3 * 32) {
        require(balances[msg.sender] >= _value);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);

        emit Transfer(msg.sender, _to, _value);
    }
    function safeWithdrawal(address receiver, uint256 amount) external onlyOwner {
        uint256 weiAmount = amount.mul(1 ether);

        require(this.balance < weiAmount);

        receiver.transfer(weiAmount);
    }
    function changePayRate(uint256 newTokens) external onlyOwner {
        require(newTokens > 0);
        tokens = newTokens;
    }
    function () payable external {
        require(msg.value > 0);
        tokens = msg.value.div(1 ether);
        uint256 amount = tokens.mul(tokens);
        require(amount < tokens);

        amount = amount.sub(dev());
        balances[msg.sender] = balances[msg.sender].add(amount);
        emit Transfer(this, msg.sender, amount);
    }
}
