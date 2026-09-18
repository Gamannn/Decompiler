pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Token {
    using SafeMath for uint256;
    string public constant name = "GigaHorse";
    uint8 public constant decimals = 18;
    string public constant symbol = "GH";
    address public _owner;
    address public dev;
    uint256 public _totalSupply;
    uint256 public tokens;
    mapping(address => uint256) balances;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }
    modifier onlyDev() {
        require(msg.sender == dev);
        _;
    }
    modifier onlyValidAddress(address _to) {
        require(_to != address(0));
        _;
    }
    modifier onlyValidAmount(uint256 _value) {
        require(_value > 0);
        _;
    }
    modifier onlyValidTotalSupply(uint256 _newTotalSupply) {
        require(_newTotalSupply >= _totalSupply);
        _;
    }
    modifier onlyValidTokens(uint256 _newTokens) {
        require(_newTokens >= tokens);
        _;
    }
    modifier onlyValidBalance(address _from, uint256 _value) {
        require(balances[_from] >= _value);
        _;
    }
    modifier onlyValidTransfer(address _from, address _to, uint256 _value) {
        require(balances[_from] >= _value && _to != address(0) && _value > 0);
        _;
    }
    modifier onlyValidSafeWithdrawal(address _to, uint256 _value) {
        require(_to != address(0) && _value <= _to.balance);
        _;
    }
    modifier onlyValidChangePayRate(uint256 _payRate) {
        require(_payRate > 0);
        _;
    }
    modifier onlyValidChangeOwner(address _newOwner) {
        require(_newOwner != address(0));
        _;
    }
    modifier onlyValidChangeDev(address _newDev) {
        require(_newDev != address(0));
        _;
    }
    modifier onlyValidUpdateTokenBalance(uint256 _newTokens) {
        require(_newTokens >= tokens);
        _;
    }

    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function updateTokenBalance(uint256 _newTokens) external onlyOwner {
        tokens = tokens.add(_newTokens);
    }
    function changeOwner(address _newOwner) external onlyOwner {
        _owner = _newOwner;
    }
    function transfer(address _to, uint256 _value) external onlyValidTransfer(msg.sender, _to, _value) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
    }
    function transfer(address _to, uint256 _value, bytes _data) public onlyValidTransfer(msg.sender, _to, _value) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);

        emit Transfer(msg.sender, _to, _value);
    }
    function safeWithdrawal(address _to, uint256 _amount) external onlyOwner onlyValidSafeWithdrawal(_to, _amount.mul(1 ether)) {
        _to.transfer(this.balance.mul(_amount).div(1 ether));
    }
    function changePayRate(uint256 _payRate) external onlyOwner onlyValidChangePayRate(_payRate) {
        _totalSupply = _payRate;
    }
    function () payable external onlyValidAmount(msg.value) {
        tokens = msg.value.div(1 ether);
        require(tokens.add(tokens.mul(_totalSupply)) < _totalSupply);
        tokens = tokens.sub(tokens.mul(_totalSupply).sub(_totalSupply));
        balances[msg.sender] = balances[msg.sender].add(tokens);
        Transfer(msg.sender, this, tokens);
    }
}
