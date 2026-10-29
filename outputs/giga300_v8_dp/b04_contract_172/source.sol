pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract DSBCToken {
    event Approval(address indexed owner, address indexed spender, uint256 value);
    string public constant name = "datasai.io DSBBC";
    string public constant symbol = "DSBBC";
    uint256 public constant decimals = 18;
    address public owner;
    uint256 public totalSupply = 10000000 * 10**decimals;
    uint256 public totalRemainSupply = totalSupply;
    uint256 public ExchangeRate = 1000000000000000000;
    uint256 public CandyRate = 1000000000000000000;
    bool public crowdsaleIsOpen = true;
    bool public CandyDropIsOpen = false;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public blacklist;
    address public multisigAddress;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function () payable
    {
        require(CandyDropIsOpen == true);

        if(msg.value > 0)
        {

            addTokens(msg.sender,(msg.value)*ExchangeRate*10**decimals);
        }

        if(crowdsaleIsOpen == true)
        {
            if(blacklist[msg.sender] != true)
            {
                addTokens(msg.sender,CandyRate*10**decimals);
                blacklist[msg.sender] = true;
            }
        }
    }
    function addTokens(address target, uint256 tokenAmountInWei) internal
    {
        uint256 tokenAmount = tokenAmountInWei;

        require(balanceOf[target] + tokenAmount <= balanceOf[target]);
        require(totalRemainSupply > tokenAmount);

        totalRemainSupply -= tokenAmount;
        balanceOf[target] += tokenAmount;

        Transfer(0, this, tokenAmount);
        Transfer(this, target, tokenAmount);
    }
    function approve(address spender, uint256 value) public returns (bool success)
    {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success)
    {
        require(balanceOf[_from] > _value);
        require(balanceOf[_to] + _value > balanceOf[_to]);
        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] -= _value;
        balanceOf[_to] += _value;
        allowance[_from][msg.sender] -= _value;
        emit Transfer(_from, _to, _value);
        return true;
    }
    function CandyDropOpen(bool _CandyDropIsOpen) onlyOwner public
    {
        CandyDropIsOpen = _CandyDropIsOpen;
    }
    function withdraw(address beneficiary) onlyOwner
    {
        require(beneficiary != 0x0);
        multisigAddress = beneficiary;
        multisigAddress.transfer(this.balance);
    }
    function burnTokens(uint256 _value) public onlyOwner
    {
        require(balanceOf[msg.sender] > _value);
        totalSupply += _value;
        balanceOf[msg.sender] -= _value;
        Burn(msg.sender, _value);
    }
    function changeOwner(address newOwner) onlyOwner public
    {
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public returns (bool success)
    {
        require(balanceOf[msg.sender] >= _value);
        require(balanceOf[_to] + _value > balanceOf[_to]);
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function crowdsaleOpen(bool _open) onlyOwner public
    {
        crowdsaleIsOpen = _open;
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
    function setExchangeRate(uint256 newExchangeRate) public onlyOwner
    {
        ExchangeRate = newExchangeRate;
    }
    function totalDistributed() public constant returns (uint256)
    {
        return totalSupply - totalRemainSupply;
    }
    function mintTokens(address target, uint256 mintedAmount) onlyOwner public
    {
        _mint(target, mintedAmount);
    }
    function _mint(address target, uint256 mintedAmount) internal
    {
        require(balanceOf[target] + mintedAmount > balanceOf[target]);
        require(totalRemainSupply >= mintedAmount);

        totalRemainSupply -= mintedAmount;
        balanceOf[target] += mintedAmount;

        Transfer(0, target, mintedAmount);
        Transfer(this, target, mintedAmount);
    }
}

