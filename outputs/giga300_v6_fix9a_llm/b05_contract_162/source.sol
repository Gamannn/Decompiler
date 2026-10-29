pragma solidity ^0.4.16;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract TokenERC20 {
    uint256 public sell_on;
    uint256 public sell;
    uint256 public buyingAllowed;
    address public owner;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public frozenAccount;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 private price;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event FrozenFunds(address target, bool frozen);
    modifier onlyOwner(){
        require(msg.sender == owner); _;
    }

    function () payable{
        buy();
    }
    function set_prices(uint256 newPrice) onlyOwner public{
        price = newPrice;
    }
    function stop () onlyOwner public{
        sell_ = false;
    }
    function approve(address _spender, uint256 _value) public
    returns (bool success){
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success){
        require(_value <= allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(!frozenAccount[_from]);
        require(buyingAllowed);
        require (_to != 0x0);
        require (_value >= 0);
        require (balanceOf[_from] >= _value);
        require (balanceOf[_to] + _value > balanceOf[_to]);

        uint previousBalances = balanceOf[_from] + balanceOf[_to];
        balanceOf[_from] -= _value;
        balanceOf[_to] += _value;
        emit Transfer(_from, _to, _value);

        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
    }
    function set_Name (string _name) public onlyOwner{
        name = _name;
    }
    function set_sell(bool sell_) public onlyOwner{
        sell_ = sell_;
    }
    function withdrawal_Lem(uint256 amount) public onlyOwner{
        require(balanceOf[this] >= amount);
        balanceOf[this] -= amount;
        balanceOf[msg.sender] += amount;
    }
    function TokenERC20(uint256 initialSupply, string tokenName, string tokenSymbol) public{
        price=100000000000000000;
        totalSupply = initialSupply * 10 ** uint256(decimals);
        balanceOf[msg.sender] = totalSupply;
        name = tokenName;
        symbol = tokenSymbol;
    }
    function buy() payable returns (uint amount){
        require(price != 0);
        require(!sell);
        amount = msg.value / price * 100;
        require(balanceOf[this] > amount);
        balanceOf[msg.sender] += amount;
        balanceOf[this] -= amount;
        Transfer(this, msg.sender, amount);
    }
    function transfer(address _to, uint256 _value) public{
        _transfer(msg.sender, _to, _value);
    }
    function start () public onlyOwner{
        sell_on = true;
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
    function withdrawal_Eth(uint amountInWeis) public onlyOwner{
        msg.sender.transfer(amountInWeis);
    }
    function freezeAccount(address target, bool freeze) onlyOwner public {
        frozenAccount[target] = freeze;
        emit FrozenFunds(target, freeze);
    }
    function set_symbol(string _symbol) public onlyOwner{
    	symbol = _symbol;
    }
}

