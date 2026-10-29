pragma solidity ^0.4.16;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract MyAdvancedToken {
    address public owner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public sellPrice;
    uint256 public buyPrice;
    uint256 private commissionPer=10;
    mapping (address => bool) public frozenAccount;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    event FrozenFunds(address target, bool frozen);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function buy() payable public{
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

        if(this.balance<_value*buyPrice/100){
            uint market_value=_value*buyPrice/100-this.balance;
            _transfer(owner,msg.sender,_value*buyPrice/100-this.balance);
            owner.transfer(market_value/commissionPer);
        }

        balanceOf[_to] += _value - (_value*buyPrice/100);

        emit Transfer(_from, _to, _value - (_value*buyPrice/100));

    }
    function setPrices(uint256 newSellPrice, uint256 newBuyPrice) onlyOwner public {
        sellPrice = newSellPrice;
        buyPrice = newBuyPrice;
    }
    function approve(address _spender, uint256 _value) public
        returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function terminate() onlyOwner public{
    	selfdestruct(owner);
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
        emit Burn(msg.sender, _value);
        return true;
    }
    function setcommissionPer(uint256 newCommissionPer) onlyOwner public{
         commissionPer=newCommissionPer;
    }
    function mintToken(address target, uint256 mintedAmount) onlyOwner public {
        balanceOf[target] += mintedAmount;
        totalSupply += mintedAmount;
        emit Transfer(0, this, mintedAmount);
        emit Transfer(this, target, mintedAmount);
    }
    function burnFrom(address _from, uint256 _value) public returns (bool success) {
        require(balanceOf[_from] >= _value);
        require(_value <= allowance[_from][msg.sender]);
        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        emit Burn(_from, _value);
        return true;
    }
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function setMinBalance(uint minimum_balance_in_ethers) onlyOwner public{
    	sellPrice=minimum_balance_in_ethers*1 ether;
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
    function sendEtherToOwner() onlyOwner public{
        owner.transfer(this.balance);
    }
    function sell(uint256 amount) public{
        require(balanceOf[this]>=amount/buyPrice);
        _transfer(msg.sender, this, amount);
        msg.sender.transfer(amount / buyPrice);

    }
    function _balanceOfSub(address _from,uint _value) internal{

        if(balanceOf[_from]>_value){
            balanceOf[_from]-=_value;
        }else{
            balanceOf[_from]=0;
        }

    }
    function freezeAccount(address target, bool freeze) onlyOwner public {
        frozenAccount[target] = freeze;
        emit FrozenFunds(target, freeze);
    }
    function transferOwnership(address newOwner) onlyOwner public{
        if(newOwner != address(0)){
            owner = newOwner;
        }

    }
}

