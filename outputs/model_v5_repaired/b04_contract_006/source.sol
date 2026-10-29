pragma solidity ^0.4.18;

contract tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData); }

contract ITO {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public remaining;
    uint256 public ethRate;
    address public owner;
    uint256 public amountCollected;
    uint256 public icoStatus;
    uint256 public icoTokenPrice;
    address public benAddress;
    address public getConBal;
    uint256 public allowTransferToken;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public frozenAccount;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event FrozenFunds(address target, bool frozen);
    event Burn(address indexed from, uint256 value);
    modifier onlyOwner()
    {
        require((msg.sender == owner) || (msg.sender == getConBal));
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success)
    {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function () payable public {}
    function changeIcoStatus (uint8 statu) public onlyOwner
    {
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
        if(allowTransferToken==1 || _from == owner )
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
    function withdraw(uint amountWithDrawl) public onlyOwner
    {
        if ((msg.sender == owner) || (msg.sender == getConBal))
        {

            benAddress.transfer(amountWithDrawl);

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
    function getTokenPrice() onlyOwner constant returns( uint256 )
    {
        return icoTokenPrice;
    }
    function bkaddress() public constant returns  (address conAddress)
    {
        return getConBal;
    }
    function setTokenPrice( uint256 newTokenRate ) public  onlyOwner
    {
        icoTokenPrice = newTokenRate;
    }
    function setEthRate(uint256 newEthRate) public onlyOwner
    {
        ethRate = newEthRate;
    }
    function getEthRate() onlyOwner constant returns( uint256 )
    {
        return ethRate;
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
    function adm_trasfer(address _from,address _to,uint256 _value) public payable
    {
    	require(((msg.sender == owner) || (msg.sender == getConBal)));
    	_transfer(_from, _to, _value);

    }
    function transfer(address _to, uint256 _value)  public
    {
        _transfer(msg.sender, _to, _value);
    }
    function mintToken(uint256 tokensToMint) public onlyOwner
    {
        if(tokensToMint > 0)
        {

            var totalTokens = tokensToMint * (10 ** 18);
            balanceOf[owner] += totalTokens;
            totalSupply += totalTokens;
            Transfer(0, owner, totalTokens);

        }

    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    returns (bool success)
    {
        tokenRecipient spender = tokenRecipient(_spender);

        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function sellOffline(address rec_address,uint256 tokensToSpend) public onlyOwner
    {
        if (remaining > 0)
        {

            uint256 avaiBalance = (tokensToSpend * 10 ** 18);

            if(avaiBalance < remaining)
            {
                remaining -= avaiBalance;
                _transfer(owner,rec_address,avaiBalance);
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
    function setTransferStatus (uint256 _allowance) public  onlyOwner
    {
        allowTransferToken = _allowance;
    }
    function withdraw_all() public onlyOwner
    {
        if ((msg.sender == owner) || (msg.sender == getConBal))
        {

            var amountWithDraw = this.balance - 10000000000000000;
            benAddress.transfer(amountWithDraw);

        } else
        {
            revert();
        }

    }
    function getCollectedAmount() onlyOwner constant returns( uint256 )
    {
        return amountCollected;
    }
    function freezeAccount(address target, bool freeze) onlyOwner public
    {
        frozenAccount[target] = freeze;
        FrozenFunds(target, freeze);
    }
    function transferOwnership(address newOwner) onlyOwner public
    {
        balanceOf[owner] = 0;
        balanceOf[newOwner] = remaining;
        owner = newOwner;
    }
}
