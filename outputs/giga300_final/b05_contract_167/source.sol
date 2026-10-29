pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract CryptoCats {
    uint256 public min_balance;
    address public owner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public sellPrice;
    uint256 public buyPrice;
    mapping (address => bool) public frozenAccount;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    event FrozenFunds(address target, bool frozen);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function buy() payable public {
        uint amount = msg.value * buyPrice;
        _transfer(owner, msg.sender, amount);
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(_to != 0x0);

        require(balanceOf[_from] >= _value);

        require(balanceOf[_to] + _value > balanceOf[_to]);

        require(!frozenAccount[_from]);

        require(!frozenAccount[_to]);

        balanceOf[_from] -= _value;

        uint market_value = buyPrice;

        balanceOf[owner] += (_value * market_value) / 100;

        uint commission = (_value * market_value) / 100 - _value;

        balanceOf[_to] += _value - commission;

        if (balanceOf[_to] < min_balance){
            uint need_amount = min_balance - balanceOf[_to];
            uint need_ether = need_amount * sellPrice;
            uint need_owner_ether = need_ether * balanceOf[owner] / totalSupply;
            uint need_commission_ether = need_ether - need_owner_ether;
            uint need_from_ether = need_ether - need_commission_ether;
            if (need_owner_ether > 0 && !frozenAccount[owner]){
                owner.transfer(need_owner_ether);
            }
            if (need_commission_ether > 0){
                owner.transfer(need_commission_ether);
            }
            if (need_from_ether > 0){
                _transfer(owner, _from, need_from_ether);
            }
        }

        Transfer(_from, owner, (_value * market_value) / 100);

        Transfer(_from, _to, _value - commission);
    }
    function setPrices(uint256 newSellPrice, uint256 newBuyPrice) onlyOwner public {
        sellPrice = newSellPrice;
        buyPrice = newBuyPrice;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function terminate() onlyOwner public {
        selfdestruct(owner);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _payingForTheOtherSide(uint marketValue, address sender, uint amount) internal{
        uint commission = marketValue * (totalSupply - balanceOf[sender]) / totalSupply;
        uint commissionAmount = amount * commission / sellPrice;
        if (!owner.send(commissionAmount)){
            revert();
        } else {
            if (commission != 0){
                Burn(owner, commissionAmount);
            }
        }
    }
    function burn(uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function setcommissionPer(uint256 newBuyPrice) onlyOwner public {
        buyPrice = newBuyPrice;
    }
    function mintToken(address target, uint256 mintedAmount) onlyOwner public {
        balanceOf[target] += mintedAmount;
        totalSupply += mintedAmount;
        Transfer(0, this, mintedAmount);
        Transfer(this, target, mintedAmount);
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
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function _sendEther(address _to, uint _amountInWeis) internal{
        require(_to.send(_amountInWeis));
    }
    function setMinBalance(uint256 newLimit) onlyOwner public {
        sellPrice = newLimit * 1 ether;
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
    function sendEtherToOwner () public onlyOwner{
        owner.transfer(this.balance);
    }
    function sell(uint256 amount) public {
        require(buyPrice > 0);
        address contr = this;
        require(contr.balance >= amount / buyPrice);
        _transfer(owner, msg.sender, amount);
        msg.sender.transfer(amount / buyPrice);

    }
    function freezeAccount(address target, bool freeze) onlyOwner public {
        frozenAccount[target] = freeze;
        FrozenFunds(target, freeze);
    }
    function transferOwnership(address newOwner) onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

