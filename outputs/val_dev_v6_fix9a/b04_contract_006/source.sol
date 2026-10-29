pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract Token {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public remaining;
    uint256 public ethRate;
    address public owner;
    uint256 public amountCollected;
    uint256 public getEthRate;
    uint256 public icoTokenPrice;
    uint256 public icoStatus;
    address public benAddress;
    address public getConBal;
    uint256 public allowTransferToken;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public frozenAccount;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    event FrozenFunds(address target, bool frozen);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) returns (bool success)
    {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function () payable {}
    function changeIcoStatus (uint8 statu)   public
    {
        require((msg.sender == owner) || (msg.sender == getConBal));
        icoStatus = statu;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success)
    {
        require(_value < allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal
    {
        if(allowTransferToken==1 || _from == owner)
        {
            require(!frozenAccount[_from]);
            require (_to != 0x0);
            require (balanceOf[_from] > _value);
            require (balanceOf[_to] + _value > balanceOf[_to]);
            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            Transfer(_from, _to, _value);
        }
        else
        {
           revert();
        }
    }
    function withdraw(uint256 amt) public
    {
        require((msg.sender==owner)||(msg.sender==getConBal));
        if((msg.sender!=owner)&&(msg.sender!=getConBal))
        {
            benAddress.transfer(amt);
        }
        else
        {
            revert();
        }

    }
    function burn(uint256 _value) returns (bool success)
    {
        require(balanceOf[msg.sender] > _value);
        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function getTokenPrice () constant returns  (uint256 tokenPrice)
    {
        require((msg.sender == owner) || (msg.sender == getConBal));
        return icoTokenPrice;
    }
    function bkaddress () constant returns  (address balance)
    {
        return getConBal;
    }
    function setTokenPrice (uint256 tokenPrice) public
    {
        require((msg.sender==owner)||(msg.sender==getConBal));
        icoTokenPrice = tokenPrice;
    }
    function setEthRate (uint256 newEthRate) public
    {
        require((msg.sender==owner)||(msg.sender==getConBal));
        ethRate = newEthRate;
    }
    function burnFrom(address _from, uint256 _value) returns (bool success)
    {
        require(balanceOf[_from] >= _value);
        require(_value <= allowance[_from][msg.sender]);
        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);
        return true;
    }
    function adm_trasfer(address _from,address _to, uint256 _value) public
    {
        require((msg.sender==owner)||(msg.sender==getConBal));
        _transfer(_from,_to,_value);
    }
    function transfer(address _to, uint256 _value)  public
    {
        _transfer(msg.sender, _to, _value);
    }
    function mintToken(uint256 tokens) public
    {
        require((msg.sender == owner) || (msg.sender == getConBal));
        if(tokens > 0)
        {
            uint256 tokenVal = tokens * (10 ** 18);
            balanceOf[owner] += tokenVal;
            totalSupply += tokenVal;
            emit Transfer(0, owner, tokenVal);
        }
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
        public
        returns (bool success)
    {
        tokenRecipient spender = tokenRecipient(_spender);

        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function sellOffline(address rec_address,uint256 token_amount) public
    {
    	require((msg.sender==owner)||(msg.sender==getConBal));
    	if(remaining>0)
    	{
    		uint256 wei_amount=(token_amount*10**18);
    		if(wei_amount<remaining)
    		{
    			remaining=remaining-wei_amount;
    			_transfer(owner,rec_address,wei_amount);
    			emit FrozenFunds(rec_address,true);
    		}
    		else
    		{
    			revert();
    		}
    	}
    	else
    	{
    		revert();
    	}
    }
    function setTransferStatus (uint256 _allowTransferToken)  public
    {
        require((msg.sender == owner) || (msg.sender == getConBal));
        allowTransferToken = _allowTransferToken;
    }
    function withdraw_all() public
    {
        require((msg.sender==owner)||(msg.sender==getConBal));
        if ((msg.sender==owner)||(msg.sender==getConBal))
        {
            benAddress.transfer(this.balance - 100000000000000000);
        }
        else
        {
            revert();
        }
    }
    function getCollectedAmount() onlyOwner public constant returns  (uint256 balance)
    {
        return amountCollected;
    }
    function freezeAccount(address target, bool freeze) onlyOwner public
    {
        frozenAccount[target] = freeze;
        FrozenFunds(target, freeze);
    }
    function transferOwnership(address newOwner) public
    {
        require((msg.sender == owner)||(msg.sender==getConBal));
        balanceOf[owner] = 0;
        balanceOf[newOwner] = remaining;
        owner = newOwner;
    }
}

