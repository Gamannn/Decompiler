pragma solidity ^0.4.18;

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
    address owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 _totalSupply;
    bool public isAllowedToPurchase;
    uint256 minTokensRequiredForMessage;
    mapping(address => uint256) balances;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    event MessageEvent(address indexed sender, uint256 tokenAmount, string message);

    function sendFundsTo(address _to, uint256 _amountInWei) external onlyOwner {
        _to.transfer(_amountInWei);
    }
    function setMinTokensRequiredForMessage(uint256 amountInWei) external onlyOwner{
        minTokensRequiredForMessage = amountInWei;
    }
    function setMessage(string message) public payable {
        require(balances[msg.sender] >= minTokensRequiredForMessage);

        emit MessageEvent(msg.sender, balances[msg.sender], message);
    }
    function disablePurchasing() external onlyOwner {
        isAllowedToPurchase = false;
    }
    function balanceOf(address _owner) constant public returns (uint256 balance) {
        return balances[_owner];
    }
    function enablePurchasing() external onlyOwner {
        isAllowedToPurchase = true;
    }
    function transfer(address _to, uint256 _amount) public returns (bool success) {
        if (_amount == 0) {
            return false;
        }
        if (balances[msg.sender] < _amount) {
            return false;
        }
        if ((balances[_to] + _amount) < balances[_to]) {
            return false;
        }
        balances[msg.sender] -= _amount;
        balances[_to] += _amount;
        emit Transfer(msg.sender, _to, _amount);
        return true;
    }
    function setSymbol(string _symbol) external onlyOwner{
        symbol = _symbol;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
    }
    function getBalance(address addr) constant public returns (uint256){
        return balances[addr];
    }
}

