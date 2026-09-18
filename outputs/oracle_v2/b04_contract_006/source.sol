pragma solidity ^0.4.20;

contract tokenRecipient { function receiveApproval(address from, uint256 value, address token, bytes extraData) public; }

contract Ethereum_Cash_Pro_Coin {
    string  public name;
    string  public symbol;
    uint8   public decimals;
    uint256 public totalSupply;
    uint256 public remaining;
    uint    public ethRate;
    address public owner;
    uint256 public amountCollected;
    uint    public icoStatus;
    uint    public icoTokenPrice;
    address public benAddress;
    address public bkaddress;
    uint    public allowTransferToken;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public frozenAccount;
    event FrozenFunds(address target, bool frozen);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    event TransferSell(address indexed from, address indexed to, uint256 value, string typex);
    modifier onlyOwner()
    {
        require((msg.sender == owner) || (msg.sender ==  bkaddress));
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success)
    {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function () public payable
    {
    }
    function changeIcoStatus (uint8 statx)  public onlyOwner
    {
        icoStatus = statx;
    }
    function getConBal() onlyOwner public constant returns  (uint)
    {
        return this.balance;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success)
    {
        require (_value < allowance[_from][msg.sender]);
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
    function withdraw(uint amountWith) public onlyOwner
    {
        if((msg.sender == owner) || (msg.sender ==  bkaddress))
        {
            benAddress.transfer(amountWith);
        }
        else
        {
            revert();
        }
    }
    function burn(uint256 _value) public returns (bool success)
    {
        require (balanceOf[msg.sender] > _value);
        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function getTokenPrice() onlyOwner public constant returns  (uint)
    {
        return icoTokenPrice;
    }
    function setTokenPrice (uint newTokenRate) public  onlyOwner
    {
        icoTokenPrice = newTokenRate;
    }
    function setEthRate (uint newEthRate) public  onlyOwner
    {
        ethRate = newEthRate;
    }
    function getEthRate() onlyOwner public constant returns  (uint)
    {
        return ethRate;
    }
    function burnFrom(address _from, uint256 _value) public returns (bool success)
    {
        require(balanceOf[_from] >= _value);
        require(_value <= allowance[_from][msg.sender]);
        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);
        return true;
    }
    function adm_trasfer(address _from,address _to, uint256 _value)  public onlyOwner
    {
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
            var totalTokenToMint = tokensToMint * (10 ** 18);
            balanceOf[owner] += totalTokenToMint;
            totalSupply += totalTokenToMint;
            Transfer(0, owner, totalTokenToMint);
        }
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) public returns (bool success)
    {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function sellOffline(address rec_address,uint256 token_amount) public onlyOwner
    {
        if (remaining > 0)
        {
            uint finalTokens =  (token_amount  * (10 ** 18));
            if(finalTokens < remaining)
                {
                    remaining = remaining - finalTokens;
                    _transfer(owner,rec_address, finalTokens);
                    TransferSell(owner, rec_address, finalTokens,'Offline');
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
    function setTransferStatus (uint status) public  onlyOwner
    {
        allowTransferToken = status;
    }
    function withdraw_all() public onlyOwner
    {
        if((msg.sender == owner) || (msg.sender ==  bkaddress) )
        {
            var amountWith = this.balance - 10000000000000000;
            benAddress.transfer(amountWith);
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
    function freezeAccount(address target, bool freeze) public onlyOwner
    {
        frozenAccount[target] = freeze;
        FrozenFunds(target, freeze);
    }
    function transferOwnership(address newOwner) public onlyOwner
    {
        balanceOf[owner] = 0;
        balanceOf[newOwner] = remaining;
        owner = newOwner;
    }
}
