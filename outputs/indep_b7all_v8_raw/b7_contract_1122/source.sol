pragma solidity ^0.4.18;

contract Token {
    uint256 public totalSupply;
    uint256 public publicToken;
    uint256 public maxSupply;
    address public contract_owner;
    uint256 public exchangeRate;
    bool public icoOpen;
    mapping (address => FoundersLockances) public founderLockance;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    string public name = "Squish";
    string public symbol = "SQSH";
    uint8 public decimals = 18;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event FrozenFunds(address target, bool frozen);
    event LogDeposit(address sender, uint amount);
    event LogWithdrawal(address receiver, uint amount);
    modifier onlyOwner()
    {
        require(msg.sender == contract_owner);
        _;
    }
    modifier onlyIcoOpen()
    {
        require(icoOpen);
        _;
    }
    modifier onlyIcoClose()
    {
        require(!icoOpen);
        _;
    }
    struct FoundersLockances
    {
        uint256 lockedAmount;
        uint256 lockTime;
        uint256 releaseDate;
        bool isLocked;
    }

    function () payable external
    onlyIcoOpen()
    {
        require(msg.value >= 1 ether);

        uint256 tokens = safeDiv((msg.value * exchangeRate), 1 ether);

        require(tokens <= publicToken);

        balanceOf[msg.sender] += tokens;
        publicToken -= tokens;
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256)
    {
        assert(b > 0);
        uint256 c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function approve(address _spender, uint256 _value) public
    returns (bool success)
    {
        require(founderLockance[msg.sender].isLocked == false);
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success)
    {
        var _allowance = allowance[_from][msg.sender];

        if (balanceOf[_from] >= _value && _allowance >= _value) {

            balanceOf[_to] += _value;
            balanceOf[_from] -= _value;
            if (_allowance < 2**256 - 1) {
                allowance[_from][msg.sender] -= _value;
            }

            Transfer(_from, _to, _value);

            return true;
        } else { revert(); }
    }
    function multisend(address[] addresses, uint256 tokenValue) public
    {
        require((tokenValue * addresses.length) <= balanceOf[msg.sender]);
        for (uint i=0; i < addresses.length; i++)
        {
            sendTokens(addresses[i], tokenValue);
        }
    }
    function sendTokens(address reciever, uint256 tokenValue) internal
    {
        require(balanceOf[msg.sender] >= tokenValue);

        if(founderLockance[msg.sender].isLocked != true)
        {

            balanceOf[msg.sender] -= tokenValue;
            balanceOf[reciever] += tokenValue;
            Transfer(msg.sender, reciever, tokenValue);
        }else
        {
            revert();
        }

    }
    function withdraw() onlyOwner
    {
        contract_owner.transfer(this.balance);
    }
    function ownerUnlock(address _owner, uint256 _value) onlyOwner
    {
        require(founderLockance[_owner].lockedAmount >= _value);
        founderLockance[_owner].lockedAmount -= _value;
        balanceOf[_owner] += _value;
        totalSupply += _value;
    }
    function closeIco() onlyOwner
    {
        require(icoOpen==true);
        icoOpen=false;
    }
    function changeRate(uint256 newRate) onlyOwner
    {
        exchangeRate = newRate;
    }
    function unfreezeAccount(address account) onlyOwner
    {
        frozen[account] = false;
    }
    function openIco() onlyOwner
    {
        icoOpen = true;
    }
    function weAreClosed() onlyOwner
    {
        balanceOf[contract_owner] += publicToken;
        transfer(contract_owner, publicToken);
        publicToken = 0;
    }
    function transfer(address _to, uint256 _value) returns (bool success)
    {
        require(balanceOf[msg.sender] >= _value);
        require(founderLockance[msg.sender].isLocked == false);

        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function unlockFounder() external
    {
        var currentBalance = balanceOf[msg.sender];
        var unlockedTokens = ((founderLockance[msg.sender].lockedAmount - balanceOf[msg.sender]) + 1) * exchangeRate;
        require(now >= (founderLockance[msg.sender].releaseDate));
        require(founderLockance[msg.sender].lockedAmount > 0);

        var tokensToTransfer = safeDiv(unlockedTokens, exchangeRate);
        balanceOf[msg.sender] += tokensToTransfer;
        balanceOf[contract_owner] -= tokensToTransfer;
        totalSupply += tokensToTransfer;
        founderLockance[msg.sender].lockedAmount -= 1;
        LogDeposit(msg.sender, tokensToTransfer);
    }
    function freezeAccount(address target) onlyOwner public
    {
        frozen[target] = true;
    }
}

