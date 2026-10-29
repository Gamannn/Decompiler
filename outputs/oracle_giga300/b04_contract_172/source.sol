pragma solidity ^0.4.18;

contract tokenRecipient {
  function receiveApproval (address _from, uint256 _value, address _token, bytes _extraData) public;
}

contract DASABI_IO_Contract {
    uint256 public totalSupply;
    address public owner;
    string  public constant name = "dasabi.io DSBC";
    string  public constant symbol = "DSBC";
    uint256 public constant decimals = 18;
    uint256 private constant etherChange = 10**18;
    uint256 public totalRemainSupply;
    uint256 public ExchangeRate;
    uint256 public CandyRate;
    bool    public crowdsaleIsOpen;
    bool    public CandyDropIsOpen;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowances;
    mapping (address => bool) public blacklist;
    address public multisigAddress;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event mintToken(address indexed _to, uint256 _value);
    event burnToken(address indexed _from, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        require (crowdsaleIsOpen == true);

        if (msg.value > 0) {
        	mintDSBCToken(msg.sender, (msg.value * ExchangeRate * 10**decimals) / etherChange);
        }

        if(CandyDropIsOpen){
         if(!blacklist[msg.sender]){
          mintDSBCToken(msg.sender, CandyRate * 10**decimals);
          blacklist[msg.sender] = true;
      }
     }
    }
    function mintDSBCToken(address _to, uint256 _amount) internal {
        require (balances[_to] + _amount > balances[_to]);
        require (totalRemainSupply > _amount);
        totalRemainSupply -= _amount;
        balances[_to] += _amount;
        mintToken(_to, _amount);
        Transfer(0x0, _to, _amount);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowances[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require (balances[_from] > _value);
        require (balances[_to] + _value > balances[_to]);
        require (_value <= allowances[_from][msg.sender]);
        balances[_from] -= _value;
        balances[_to] += _value;
        allowances[_from][msg.sender] -= _value;
        Transfer(_from, _to, _value);
        return true;
    }
    function CandyDropOpen(bool _CandyDropIsOpen) public onlyOwner{
        CandyDropIsOpen = _CandyDropIsOpen;
    }
    function withdraw(address _multisigAddress) public onlyOwner {
        require(_multisigAddress != 0x0);
        multisigAddress = _multisigAddress;
        multisigAddress.transfer(this.balance);
    }
    function burnTokens(uint256 _amount)public onlyOwner {
        require (balances[msg.sender] > _amount);
        totalRemainSupply += _amount;
        balances[msg.sender] -= _amount;
        burnToken(msg.sender, _amount);
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
    function changeOwner(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require (balances[msg.sender] >= _value);
        require (balances[_to] + _value > balances[_to]);
        balances[msg.sender] -= _value;
        balances[_to] += _value;
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function crowdsaleOpen(bool _crowdsaleIsOpen) public onlyOwner{
        crowdsaleIsOpen = _crowdsaleIsOpen;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) public returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        approve(_spender, _value);
        spender.receiveApproval(msg.sender, _value, this, _extraData);
        return true;
    }
    function setExchangeRate(uint256 _ExchangeRate) public onlyOwner {
        ExchangeRate = _ExchangeRate;
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowances[_owner][_spender];
    }
    function totalDistributed() public constant returns (uint256)  {
        return totalSupply - totalRemainSupply ;
    }
    function mintTokens(address _sendTo, uint256 _sendAmount)public onlyOwner {
        mintDSBCToken(_sendTo, _sendAmount);
    }
}

