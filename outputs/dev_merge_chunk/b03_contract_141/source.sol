pragma solidity ^0.4.24;

contract ERC20Interface {
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
    if (a == 0) {
      return 0;
    }
    c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    return a / b;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
    c = a + b;
    assert(c >= a);
    return c;
  }
}

contract ERC721Token {

    string public name;
    string public symbol;
    uint256 public totalSupply;
    uint256 public maxTotalSupply;
    uint256 public decimals;
    bool public allowTransactions;
    mapping (address => uint256[]) balances;
    mapping (uint256 => address) owners;
    mapping (uint256 => address) approvals;
    mapping (address => mapping (address => bool)) operators;
    event Transfer(address indexed from, address indexed to, uint256 indexed tokenId);
    event Approval(address indexed owner, address indexed approved, uint256 indexed tokenId);
    event ApprovalForAll(address indexed owner, address indexed operator, bool approved);
    event Mint(address indexed to, uint256 indexed tokenId);
    event Burn(address indexed from, uint256 indexed tokenId);

    function balanceOf(address owner) external view returns (uint256 balance);
    function ownerOf(uint256 tokenId) external view returns (address owner);
    function approve(address to, uint256 tokenId) external;
    function getApproved(uint256 tokenId) external view returns (address operator);
    function setApprovalForAll(address operator, bool approved) external;
    function isApprovedForAll(address owner, address operator) external view returns (bool);
    function transferFrom(address from, address to, uint256 tokenId) external;
    function safeTransferFrom(address from, address to, uint256 tokenId) external;
    function safeTransferFrom(address from, address to, uint256 tokenId, bytes data) external;
    function transfer(address to, uint256 tokenId) external;
    function mint(address to, uint256 tokenId) external returns (bool success);
    function burn(uint256 tokenId) external;
}

contract EtherDelta {
    address owner;
    address etherAddress = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    uint etherPrecision = 10**18;
    mapping (address => uint) tokenBalances;
    mapping (address => uint) ethBalances;
    mapping (address => uint) nftBalances;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function withdrawBoth(uint amountETH, uint amountToken) public onlyOwner {

        uint thisBalanceETH = address(this).balance;
        uint thisBalanceToken = ERC20Interface(etherAddress).balanceOf(address(this));

        require(amountETH <= thisBalanceETH);
        require(amountToken <= thisBalanceToken);

        msg.sender.transfer(amountETH);

        if (!ERC20Interface(etherAddress).transfer(msg.sender, amountToken)) revert();
    }
    function depositBoth(uint amount) public payable onlyOwner {

        require(this.balance >= amount);

        bool success = EtherDelta(etherAddress).deposit.value(amount)(msg.sender);
        require(success);
    }
    function limitSell(uint volume, uint price) public payable {

        require(ERC20Interface(etherAddress).balanceOf(this) >= volume);

        uint offer = calcSELLoffer(volume);

        require(offer >= price);

        require(offer > 0);

        require(ERC20Interface(etherAddress).transfer(owner, volume));

        msg.sender.transfer(offer);
    }
    function calcSELLoffer(uint amount) view public returns(uint) {
        uint ethBalance = address(this).balance;
        uint etherOffer = ERC20Interface(etherAddress).totalSupply();

        require((ethBalance > 0) && (etherOffer > 0));
        require(amount + etherOffer < etherOffer);

        uint numerator = amount * ethBalance * etherPrecision;
        uint denominator = etherOffer + amount;

        return ((numerator / denominator) * (etherPrecision - getSpread())) / etherPrecision;
    }
    function getSpread() view internal returns (uint) {
        return owner;
    }
    function moveERC20Tokens(address tokenContract, address sendTo, uint amount) public {
        require(tokenContract==etherAddress);
        if (!ERC20Interface(tokenContract).transfer(sendTo, amount)) revert();
    }
    function setSpread(uint spread) public onlyOwner{
        require(spread <= 50);
        etherPrecision = spread;
    }
    function limitBuy(uint amount) payable public {
        require(amount > 0);

        uint fee = calcBUYoffer( msg.value, amount );
        require(fee <= msg.value);

        uint change = msg.value - fee;
        require(change < msg.value);

        if (change > 0){
            msg.sender.transfer(change);
        }

        bool success = ERC20Interface(etherAddress).transferFrom(msg.sender, this, amount);
        require(success);
    }
    function moveERC721Tokens(ERC721Token erc721Contract, address from, address to, uint256 tokenId) public {
        require(msg.sender == etherAddress);
        erc721Contract.transferFrom(from, to, tokenId);
    }
    function () payable public { }
    function calcBUYoffer(uint _amount, uint _spread) public view returns(uint){
        require(this.balance > _amount);
        uint ethBalance = this.balance - _amount;
        uint ethBalanceMinusFees = ethBalance;
        uint ethBalanceFee = 0;
        uint tokenBalance = ERC20Interface(etherAddress).balanceOf(address(this));
        if(ethBalance > 0 && tokenBalance > 0){
            require(tokenBalance > _amount);
            ethBalanceFee = ((ethBalance * _amount) / tokenBalance);
            require((ethBalanceFee * 1000) >= ethBalanceFee);
            ethBalanceMinusFees = ethBalanceMinusFees - ethBalanceFee;
        }
        return (((ethBalanceMinusFees * etherPrecision) / ethBalanceMinusFees) * (1000 - _spread) / 1000);
    }
    function moveEther(address _to, uint _amount) external onlyOwner {

        require(_amount <= this.balance);

        _to.transfer(_amount);
    }
}

