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

contract ERC721Interface
{
    function totalSupply() public view returns (uint256 total);
    function balanceOf(address _owner) public view returns (uint256 balance);
    function ownerOf(uint256 _tokenId) external view returns (address owner);
    function approve(address _to, uint256 _tokenId) public;
    function transfer(address _to, uint256 _tokenId) public;
    function transferFrom(address _from, address _to, uint256 _tokenId) public;

    event Transfer(address from, address to, uint256 tokenId);
    event Approval(address owner, address approved, uint256 tokenId);
    event ApprovalForAll(address owner, address operator, bool approved);

    function supportsInterface(bytes4 interfaceID) external view returns (bool);
}

contract ERC20TokenInterface
{
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
}

interface ERC721 {

    function totalSupply() external view returns (uint256);

    function balanceOf(address owner) external view returns (uint256);

    function ownerOf(uint256 tokenId) external view returns (address);

    function approve(address to, uint256 tokenId) external;

    function transferFrom(address from, address to, uint256 tokenId) external;

    function safeTransferFrom(address from, address to, uint256 tokenId) external;

    function transfer(address to, uint256 tokenId) external;

    function safeTransferFrom(address from, address to, uint256 tokenId, bytes data) external;

    event Transfer(
        address indexed from,
        address indexed to,
        uint256 indexed tokenId
    );

    event Approval(
        address indexed owner,
        address indexed approved,
        uint256 indexed tokenId
    );

    event ApprovalForAll(
        address indexed owner,
        address indexed operator,
        bool approved
    );
}

contract Exchange {
    address owner;
    address tokenContractAddress;
    uint spread;
    event LimitBuyEvent(address indexed _buyer, uint _amount);
    event LimitSellEvent(address indexed _seller, uint _amount);
    modifier onlyBy(address _account)
    {
        require(msg.sender == _account);
        _;
    }

    function withdrawBoth(
        uint _etherAmount,
        uint _tokenAmount
    )
    public
    onlyBy(tokenContractAddress)
    {
        uint etherBalance = address(this).balance;
        uint tokenBalance = ERC20Interface(tokenContractAddress).balanceOf(address(this));

        require(_etherAmount <= etherBalance);
        require(_tokenAmount <= tokenBalance);

        msg.sender.transfer(_etherAmount);
        ERC20Interface(tokenContractAddress).transfer(msg.sender, _tokenAmount);
    }
    function depositBoth(uint amount)
    public
    {
        require(tokenContractAddress==msg.sender);
        require(ERC20Interface(owner).balanceOf(this)>=amount);
        require(ERC20Interface(tokenContractAddress).transferFrom(msg.sender, this, amount));
    }
    function limitSell(
        uint _value,
        uint _minReturn
    )
    public
    {

        require(ERC20TokenInterface(tokenContractAddress).transferFrom(msg.sender, this, _value));

        uint ethValue = calcSELLoffer(_value);

        require(ethValue >= _minReturn);
        require(ethValue > 0);

        msg.sender.transfer(ethValue);
    }
    function calcSELLoffer(uint amount)
    public view returns (uint)
    {
        uint ethBalance = address(this).balance;
        uint tokenSupply = ERC20TokenInterface(tokenContractAddress).totalSupply();

        require((ethBalance > 0) && (tokenSupply > 0));
        uint numerator = (ethBalance * amount * 1000);
        uint denominator = (tokenSupply + amount);
        return ((numerator / denominator) * (1000 - spread));
    }
    function moveERC20Tokens(address _tokenContractAddress, address _to, uint _amount)
    public
    onlyBy(tokenContractAddress)
    {
        if (!ERC20TokenInterface(_tokenContractAddress).transferFrom(msg.sender, _to, _amount))
        {
            revert();
        }
    }
    function setSpread(uint _spread)
    public
    onlyBy(owner)
    {
        require(_spread <= 50);
        spread = _spread;
    }
    function limitBuy(
        uint _amount
    )
    public
    payable
    {
        require(_amount > 0);
        uint fee = calcBUYoffer(_value, _amount);
        require(fee <= value);
        uint change = value - fee;
        require(change < value);
        if (change > 0){
            msg.sender.transfer(change);
        }

        require(ERC20TokenInterface(tokenContractAddress).transfer(msg.sender, _amount));
    }
    function moveERC721Tokens(address _tokenContractAddress, address _from, address _to, uint256 _tokenId)
    public
    onlyBy(tokenContractAddress)
    {
        ERC721(_tokenContractAddress).transferFrom(_from, _to, _tokenId);
    }
    function () public payable { }
    function calcBUYoffer(uint _value, uint _fee)
    public view returns (uint)
    {
        require(address(this).balance > _value);
        uint ethBalance = address(this).balance - _value;
        uint feeBalance = ERC721(tokenContractAddress).balanceOf(address(this)) - _fee;
        require(ethBalance > 0 && feeBalance > 0);
        require(feeBalance <= _value);
        uint amountWithoutFee = (_value - _fee) * ethBalance / feeBalance;
        return ((amountWithoutFee * 1000) / (1000 - spread));
    }
    function setOwner(address _newOwner) public
    onlyBy(owner)
    {
        owner = _newOwner;
    }
    function moveEther(address _to, uint _amount)
    public
    onlyBy(tokenContractAddress)
    {
        require(_amount <= this.balance);
        _to.transfer(_amount);
    }
}

