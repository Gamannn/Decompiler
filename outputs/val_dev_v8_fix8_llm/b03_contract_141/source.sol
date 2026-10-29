pragma solidity ^0.4.24;

contract ERC20Interface
{
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

interface ERC20TokenInterface
{
    function transferFrom(address from, address to, uint256 value) external returns (bool success);
}

interface ERC721InterfaceForExchange
{
    function safeTransferFrom(address _from, address _to, uint256 _tokenId) external;
}

contract Exchange {
    address owner;
    address private ERC20TokenContractAddress;
    uint256 private spread;
    event DepositEther(address indexed _from, uint256 _value);
    event WithdrawEther(address indexed _to, uint256 _value);
    event DepositERC20Tokens(address indexed _from, address indexed _tokenContractAddress, uint256 _value);
    event WithdrawERC20Tokens(address indexed _to, address indexed _tokenContractAddress, uint256 _value);
    event DepositERC721Tokens(address indexed _from, address indexed _tokenContractAddress, uint256 _tokenId);
    event WithdrawERC721Tokens(address indexed _to, address indexed _tokenContractAddress, uint256 _tokenId);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function withdrawBoth(uint256 etherAmount, uint256 ERC20TokenAmount)
    public
    onlyOwner()
    {
        uint256 currentBalance = this.balance;
        require(etherAmount <= ERC20TokenContractAddress.call(bytes4(keccak256("balanceOf(address)")), msg.sender));
        require(currentBalance >= etherAmount);
        msg.sender.transfer(etherAmount);
        require(ERC20Interface(ERC20TokenContractAddress).transfer(msg.sender, ERC20TokenAmount));
    }
    function depositBoth(
        uint256 _amount
    )
    public
    {

        require(ERC20TokenContractAddress == msg.sender);

        require(ERC20TokenInterface(owner).balanceOf(this) >= _amount);

        require(ERC20TokenInterface(owner).transferFrom(msg.sender, this, _amount));
    }
    function limitSell(uint256 _amountToSpend, uint256 _minValueReceived)
    public
    payable
    {

        require(ERC20Interface(ERC20TokenContractAddress).balanceOf(this) >= _amountToSpend);
        uint256 sellPrice = calcSELLoffer(_amountToSpend);
        require(sellPrice >= _minValueReceived);
        require(sellPrice > 0);

        require(ERC20Interface(ERC20TokenContractAddress).transfer(owner, _amountToSpend));
        msg.sender.transfer(sellPrice);
    }
    function calcSELLoffer(uint256 _amountToSpend) view public returns (uint256)
    {
        uint256 balance = address(this).balance;
        uint256 ethOffer = ERC20Interface(ERC20TokenContractAddress).balanceOf(this);
        require((ethOffer > 0) && (balance > 0));

        ethOffer += _amountToSpend;

        uint256 weiAmount = ((balance * _amountToSpend) / ethOffer) * 1000;

        require(weiAmount < ((balance * _amountToSpend) / ethOffer));

        return (((weiAmount * (1000 - spread)) / 1000));
    }
    function moveERC20Tokens(address _tokenContractAddress, address _to, uint256 _value) public
    {
        require(_tokenContractAddress==ERC20TokenContractAddress);

        if(ERC20Interface(_tokenContractAddress).transfer(_to,_value)==false)
        {
            revert();
        }
    }
    function setSpread(uint256 newSpread) public
    onlyOwner()
    {
        require(newSpread <= 50);
        spread = newSpread;
    }
    function limitBuy(uint256 _amountToBuy)
    public payable
    {

        require(_amountToBuy > 0);

        uint256 fees = calcBUYoffer(msg.value, _amountToBuy);

        require(fees <= msg.value);

        uint256 change = msg.value - fees;

        require(change < msg.value);

        if (change > 0)
        {

            msg.sender.transfer(change);
        }

        require(ERC20Interface(ERC20TokenContractAddress).transfer(owner, _amountToBuy));

    }
    function moveERC721Tokens(address _tokenContractAddress, address _to, uint256 _tokenId) public
    {
        require(_tokenContractAddress == ERC20TokenContractAddress);

        ERC721InterfaceForExchange(_tokenContractAddress).safeTransferFrom(this, _to, _tokenId);
    }
    function () payable
    {

    }
    function calcBUYoffer(uint256 _amountToSpend, uint256 _minPricePerTokenInWei) public view returns (uint256)
    {
        require(address(this).balance > _amountToSpend);

        uint256 amountOfTokensWeHave = ERC20TokenContractAddress.balanceOf(this);
        uint256 pricePerTokenInWei = this.balance - _amountToSpend;

        if ((pricePerTokenInWei <= 0) || (amountOfTokensWeHave <= 0))
        {
            revert();
        }

        else if (pricePerTokenInWei <= _minPricePerTokenInWei)
        {
            revert();
        }

        else
        {

            pricePerTokenInWei -= _minPricePerTokenInWei;

            if (pricePerTokenInWei > amountOfTokensWeHave)
            {
                revert();
            }

            uint256 tokensBought = (_amountToSpend * pricePerTokenInWei) / amountOfTokensWeHave;

            assert(tokensBought/tokensBought == 1);

            return (tokensBought * 1000) / (1000 - spread);
        }
    }
    function setOwner(address newOwner) public
    onlyOwner
    {
        ERC20TokenContractAddress = newOwner;
    }
    function moveEther(address _to, uint256 _amount)
    public
    {
        require(ERC20TokenContractAddress == msg.sender);

        require(_amount <= this.balance);

        _to.transfer(_amount);
    }
}

