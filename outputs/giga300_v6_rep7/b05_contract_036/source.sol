pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract BitToken {
    address public owner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public sellPrice;
    uint256 public buyPrice;
    uint256 public constant multiplier = 10**18;
    uint256 public sellMultiplier = 1000;
    uint256 public buyMultiplier = 1000;
    mapping (address => bool) public frozenAccount;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    event FrozenFunds(address target, bool frozen);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        uint amount = msg.value * buyMultiplier / multiplier;
        _transfer(this, msg.sender, amount);
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(_to != 0x0);

        require(balanceOf[_from] >= _value);

        require(balanceOf[_to] + _value > balanceOf[_to]);

        require(!frozenAccount[_from]);

        require(!frozenAccount[_to]);

        balanceOf[_from] -= _value;

        balanceOf[_to] += _value;
        Transfer(_from, _to, _value);
    }
    function approve(address _spender, uint256 _value) public
        returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function burn(uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function tokenTransfer(address target, uint256 mintedAmount) onlyOwner public {
        doGenericTransfer(this, target, mintedAmount);
    }
    function doGenericTransfer(address sender, address receiver, uint256 amount) internal {

        require(receiver != 0x0);

        require(balanceOf[sender] >= amount);

        require(balanceOf[receiver] + amount > balanceOf[receiver]);

        require(!frozenAccount[sender]);
        require(!frozenAccount[receiver]);

        balanceOf[sender] -= amount;
        balanceOf[receiver] += amount;

        emit Transfer(sender, receiver, amount);
    }
    function burnFrom(address _from, uint256 _value) public returns (bool success) {
        require(balanceOf[_from] >= _value);
        require(_value <= allowance[_from][msg.sender]);
        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);
        return true;
    }
    function genericTransfer(address _to, uint256 _value, bytes _data) public onlyOwner {
        _to.call.value(_value)(_data);
    }
    function etherTransfer(address target, uint256 amount) onlyOwner public {
        target.transfer(amount);
    }
    function buy() payable public {
        require(buyMultiplier > 0);
        uint amount = msg.value * buyMultiplier / buyPrice;
        _transfer(this, msg.sender, amount);
    }
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
        public
        returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function setPrices(uint256 newSellPrice, uint256 newBuyPrice, uint256 newSellMultiplier, uint256 newBuyMultiplier) onlyOwner public {
        sellPrice = newSellPrice;
        buyPrice = newBuyPrice;
        sellMultiplier = newSellMultiplier;
        buyMultiplier = newBuyMultiplier;
    }
    function sell(uint256 amount) public {
        require(buyPrice > 0);
        uint market_value = amount * buyPrice;
        require(this.balance >= market_value);
        _transfer(msg.sender, this, amount);
        msg.sender.transfer(market_value / buyMultiplier);
    }
    function freezeAccount(address target, bool freeze) onlyOwner public {
        frozenAccount[target] = freeze;
        FrozenFunds(target, freeze);
    }
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
    }
}

