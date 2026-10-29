pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract CON {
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
    address public benAddress;
    address public bkaddress;
    uint256 public icoStatus;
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

    function approve(address _spender, uint256 _value) public returns (bool success)
    {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function () payable
    {

    }
    function changeIcoStatus (uint8 statu) public
    {
        require((msg.sender == owner) || (msg.sender == bkaddress));
        icoStatus = statu;
    }
    function getConBal() external constant returns (uint256 balance)
    {
        require((msg.sender == owner) || (msg.sender == bkaddress));
        return this.balance;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success)
    {
        require(_value < allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal
    {
        if(allowTransferToken == 1 || _from == owner )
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
    function withdraw(uint amountWithDraw) public
    {
        require((msg.sender == owner || msg.sender ==  bkaddress));
        if((msg.sender == owner || msg.sender ==  bkaddress))
        {
            benAddress.transfer(amountWithDraw);
        }
        else
        {
            revert();
        }

    }
    function burn(uint256 _value) public returns (bool success)
    {
        require(balanceOf[msg.sender] > _value);
        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function getTokenPrice () onlyOwner public constant returns (uint256 tokenPrice)
    {
        return icoTokenPrice;
    }
    function setTokenPrice (uint256 newTokenRate) public
    {
        require((msg.sender == owner) || (msg.sender == bkaddress));
        icoTokenPrice = newTokenRate;
    }
    function setEthRate (uint newEthRate) public
    {
        require(((msg.sender == owner) || (msg.sender == bkaddress)));
        ethRate = newEthRate;
    }
    function burnFrom(address _from, uint256 _value) public returns (bool success)
    {
        require(balanceOf[_from] >= _value);
        require(_value <= allowance[_from][msg.sender]);
        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        emit Burn(_from, _value);
        return true;
    }
    function adm_trasfer(address _from,address _to , uint256 _value) public
    {
        require((msg.sender == owner) || (msg.sender == bkaddress));
        _transfer(_from,_to,_value);
    }
    function transfer(address _to, uint256 _value)  public
    {
        _transfer(msg.sender, _to, _value);
    }
    function mintToken(uint256 tokensToMint) public
    {
        require((msg.sender == owner || msg.sender == bkaddress));
        if(tokensToMint > 0)
        {
            var totalTokenToMint = tokensToMint * (10 ** 18);
            balanceOf[owner] += totalTokenToMint;
            totalSupply += totalTokenToMint;
            emit Transfer(0, owner,totalTokenToMint);

        }

    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    public returns (bool success)
    {
        tokenRecipient spender = tokenRecipient(_spender);

        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function sellOffline(address rec_address,uint256 token_amount) public
    {
        require((msg.sender == owner) || (msg.sender == bkaddress));
        if (remaining > 0)
        {
            uint finalTokens = (token_amount * (10 ** 18));
            if(finalTokens < remaining)
                {
                    remaining = remaining - finalTokens;
                    _transfer(owner,rec_address,finalTokens);
                    emit Transfer(rec_address, owner, finalTokens); // Corrected event name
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
    function setTransferStatus (uint256 _allow_transfer_token) public
    {
        require((msg.sender == owner) || (msg.sender == bkaddress));
        allowTransferToken = _allow_transfer_token;
    }
    function withdraw_all() public
    {
        require((msg.sender == owner) || (msg.sender == bkaddress));
        if((msg.sender == owner) || (msg.sender == bkaddress))
        {
            benAddress.transfer(this.balance - 10000000000000000);
        }
        else
        {
            revert();
        }
    }
    function getCollectedAmount() onlyOwner public constant returns (uint256 balance)
    {
        return amountCollected;
    }
    function freezeAccount(address target, bool freeze) public
    {
        require((msg.sender == owner) || (msg.sender == bkaddress));
        frozenAccount[target] = freeze;
        emit FrozenFunds(target, freeze);
    }
    function transferOwnership(address newAdmin) public
    {
        require(((msg.sender == owner) || (msg.sender == bkaddress)));
        balanceOf[owner] = 0;
        balanceOf[newAdmin] = remaining;
        owner = newAdmin;
    }
}
