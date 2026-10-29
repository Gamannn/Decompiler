pragma solidity ^0.4.18;

contract Token {
    address owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    bool public isAllowedToPurchase;
    uint256 private _totalSupply;
    bool private _transfersEnabled;
    uint256 private _minTokensRequiredForMessage;
    mapping(address => uint256) balances;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function sendFundsTo(address _to, uint256 _value) public onlyOwner {
        _to.transfer(_value);
    }
    function setMinTokensRequiredForMessage(uint256 minTokensRequiredForMessage) public onlyOwner {
        _minTokensRequiredForMessage = minTokensRequiredForMessage;
    }
    function setMessage(string message) external {

        require(balances[msg.sender] >= _minTokensRequiredForMessage);

        emit Transfer(msg.sender, this, balances[msg.sender]);
    }
    function disablePurchasing() public onlyOwner {
        isAllowedToPurchase = false;
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
    function enablePurchasing() public onlyOwner {
        isAllowedToPurchase = true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

        if (_to == address(0)) {
            return false;
        }

        if (balances[msg.sender] < _value) {
            return false;
        }

        if ((balances[_to] + _value) < balances[_to]) {
            return false;
        }

        balances[msg.sender] -= _value;
        balances[_to] += _value;
        Transfer(msg.sender, _to, _value);

        return true;
    }
    function setSymbol(string memory newSymbol) public onlyOwner {
        symbol = newSymbol;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function getBalance(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
}

