pragma solidity ^0.4.18;

contract tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData); }

contract DSBC {
    string public constant name = "datasabi.io DSB";
    string public constant symbol = "DSB";
    uint256 public constant decimals = 18;
    address public owner;
    uint256 public totalSupply;
    uint256 public totalRemainSupply;
    uint256 public totalDistributed;
    uint256 public ExchangeRate;
    uint256 public CandyRate;
    bool public crowdsaleIsOpen;
    bool public CandyDropIsOpen;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public blacklist;
    address public multisigAddress;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier isCandyDropOpen {
    	require(CandyDropIsOpen);
    	_;
    }
    modifier isCrowdsaleOpen {
    	require(crowdsaleIsOpen);
    	_;
    }
    modifier isNotBlacklisted {
    	require(!blacklist[msg.sender]);
    	_;
    }

    function () payable isCrowdsaleOpen isNotBlacklisted {

    	uint256 tokenAmount = msg.value * ExchangeRate * (10 ** decimals);

    	mintTokens(msg.sender, tokenAmount);

    	if (crowdsaleIsOpen) {
    		msg.sender.transfer( msg.value * CandyRate );
    		blacklist[msg.sender] = true;
    	}
    }
    function mintTokens(address target, uint256 mintedAmount) internal {

    	require(balanceOf[target] + mintedAmount > balanceOf[target]);

    	require(totalRemainSupply > mintedAmount);

    	totalRemainSupply -= mintedAmount;
    	balanceOf[target] += mintedAmount;

    	emit Transfer(this, target, mintedAmount);
    	emit Transfer(0, target, mintedAmount);
    }
    function approve(address spender, uint256 value)
    public
    returns (bool success) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {

        require(balanceOf[_from] > _value);

        require(balanceOf[_to] + _value > balanceOf[_to]);

        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] -= _value;

        balanceOf[_to] += _value;

        allowance[_from][msg.sender] -= _value;

        emit Transfer(_from, _to, _value);

        return true;
    }
    function CandyDropOpen(bool _isCandyDropOpen) public onlyOwner {
    	CandyDropIsOpen = _isCandyDropOpen;
    }
    function withdraw(address _multisigAddress) public onlyOwner {
    	require(_multisigAddress != 0x0);
    	multisigAddress = _multisigAddress;
    	uint256 etherBalance = this.balance;
    	multisigAddress.transfer(etherBalance);
    }
    function burnTokens(uint256 _amount) public onlyOwner {

    require(balanceOf[msg.sender] > _amount);

    totalRemainSupply += _amount;

    balanceOf[msg.sender] -= _amount;

    Transfer(msg.sender, this, _amount);
    }
    function changeOwner(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender] >= _value);
        require(balanceOf[_to] + _value > balanceOf[_to]);

        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);

        return true;
    }
    function crowdsaleOpen(bool open) public onlyOwner {
    	crowdsaleIsOpen = open;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
        returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);

        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function setExchangeRate(uint256 _ExchangeRate) public onlyOwner{
    	ExchangeRate = _ExchangeRate;
    }
    function addBalance(address target, uint256 mintedAmount) internal {

    	uint256 previousBalanceTo = balanceOf[target];

    	balanceOf[target] += mintedAmount;

    	if(balanceOf[target] > previousBalanceTo){

    		totalRemainSupply -= mintedAmount;

    		emit Transfer(0, target, mintedAmount);

    		emit Transfer(this, target, mintedAmount);
    	}else{

    		revert();
    	}
    }
}

