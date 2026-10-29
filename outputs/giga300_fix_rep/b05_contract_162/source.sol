pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract TokenERC20 {
    address public owner;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => bool) public frozenAccount;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 price;
    bool sell_on;
    bool buy_on;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event FrozenFunds(address target, bool frozen);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public{
        buy();
    }
    function set_prices (uint256 newPrices) public onlyOwner{
        price = newPrices;
    }
    function stop() onlyOwner public{
        sell_on = false;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        require(allowed[_from][msg.sender] >= _value);

        allowed[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(!frozenAccount[_from]);
        require(buy_on);
        require (_to != 0x0);
        require (_value >= 0);
        require (balances[_from] >= _value);
        require (balances[_to] + _value > balances[_to]);

        uint previousBalances = balances[_from] + balances[_to];

        balances[_from] -= _value;
        balances[_to] += _value;
        Transfer(_from, _to, _value);

        assert(balances[_from] + balances[_to] == previousBalances);
    }
    function set_Name(string newName) onlyOwner public {
        name = newName;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function set_sell(bool sell) onlyOwner public {
        sell_on = sell;
    }
    function withdrawal_Lem(uint256 amount) onlyOwner public {

        require(balances[this] >= amount);

        balances[this] -= amount;
        balances[msg.sender] += amount;
    }
    function TokenERC20(uint256 initialSupply, string tokenName, string tokenSymbol) public {
        totalSupply = 1000000000000000000;
        balances[owner] = totalSupply;
        name = "Lemcoin";
        symbol = "LEM";
    }
    function buy() payable returns (uint amount){
        require(price != 0);
        require(buy_on);
        amount = msg.value / price * 100;
        require(balances[this] > amount);
        balances[msg.sender] += amount;
        balances[this] -= amount;
        Transfer(this, msg.sender, amount);
    }
    function transfer(address _to, uint256 _value) public {

        _transfer(msg.sender, _to, _value);
    }
    function start () public onlyOwner{
        buy_on = true;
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
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function freezeAccount(address target, bool freeze) onlyOwner public {
        frozenAccount[target] = freeze;
        FrozenFunds(target, freeze);
    }
    function set_symbol(string _symbol) onlyOwner public {
        symbol = _symbol;
    }
}

