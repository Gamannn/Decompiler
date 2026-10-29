pragma solidity ^0.4.11;

contract Token {
    address owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 totalSupply;
    bool public isAllowedToPurchase;
    uint256 minTokensRequiredForMessage;
    mapping (address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function sendFundsTo(address targetAddress, uint256 amountInWei) onlyOwner {
        targetAddress.transfer(amountInWei);
    }
    function setMinTokensRequiredForMessage(uint256 newMinimumTokensRequired) onlyOwner {
        minTokensRequiredForMessage = newMinimumTokensRequired;
    }
    function setMessage(string message) payable {
        require(balanceOf[msg.sender] >= minTokensRequiredForMessage);

        Transfer(msg.sender, this, balanceOf[msg.sender]);
        msg.sender.transfer(msg.value);
    }
    function disablePurchasing() onlyOwner {
        isAllowedToPurchase = false;
    }
    function enablePurchasing() onlyOwner {
        isAllowedToPurchase = true;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {

        if (_value == 0) {
            return false;
        }

        if (balanceOf[msg.sender] < _value) {
            return false;
        }

        if (balanceOf[_to] + _value < balanceOf[_to]) {
            return false;
        }

        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;

        Transfer(msg.sender, _to, _value);

        return true;
    }
    function setSymbol(string _symbol) onlyOwner {
        symbol = _symbol;
    }
    function transferOwnership(address newOwner) onlyOwner {
        owner = newOwner;
    }
    function getBalance(address addr) constant returns (uint256 balance) {
        return balanceOf[addr];
    }
}

