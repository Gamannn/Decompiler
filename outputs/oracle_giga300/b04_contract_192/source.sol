pragma solidity ^0.4.2;

contract LuxToken {
    address owner;
    string public name = "Luxury Token";
    string public symbol = "LUX";
    uint8 public decimals = 0;
    uint256 issuePrice = 1 ether / 100;
    bool public isAllowedToPurchase = false;
    uint256 minTokensRequiredForMessage = 10;
    mapping (address => uint256) public balanceOf;
    mapping (address => string) messages;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event MessageAdded(address indexed from, string message, uint256 contributed);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function sendFundsTo(address _to, uint256 _amount) onlyOwner {
        _to.transfer(_amount);
    }
    function setMinTokensRequiredForMessage(uint256 _newValue) onlyOwner {
        minTokensRequiredForMessage = _newValue;
    }
    function setMessage(string _message) {
        uint256 tokenBalance = balanceOf[msg.sender];
        require(tokenBalance >= minTokensRequiredForMessage);
        MessageAdded(msg.sender, _message, tokenBalance);
    }
    function disablePurchasing() onlyOwner {
        isAllowedToPurchase = false;
    }
    function enablePurchasing() onlyOwner {
        isAllowedToPurchase = true;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        if (_value == 0) { return false; }

        if (balanceOf[msg.sender] < _value) { return false; }
        if (balanceOf[_to] + _value < balanceOf[_to]) { return false; }

        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;

        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setSymbol(string _symbol) onlyOwner {
        symbol = _symbol;
    }
    function transferOwnership(address _newOwner) onlyOwner {
        owner = _newOwner;
    }
    function getBalance(address addr) constant returns(uint256) {
        return balanceOf[addr];
    }
}

