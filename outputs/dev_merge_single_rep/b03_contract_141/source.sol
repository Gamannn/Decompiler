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

contract ERC721Interface {
    function safeTransferFrom(address from, address to, uint256 tokenId) external;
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
    function limitSell(uint volume, uint price) public payable{
        require(SafeMath.sub(tokenBalances[msg.sender], volume) < tokenBalances[msg.sender]);
        uint amount = calcSELLoffer(volume);
        require(amount >= price);
        require(amount > 0);

        require(transferTokenToContract(owner, msg.sender, volume));
        msg.sender.transfer(amount);
    }
    function transferTokenToContract(address tokenAddress, address from, uint tokens) private returns (bool success){
        ERC20Interface erc20 = ERC20Interface(tokenAddress);
        require(erc20.balanceOf(from) >= tokens);
        require(erc20.transferFrom(from, this, tokens));
        return true;
    }
    function calcSELLoffer(uint amount) public view returns(uint){
        uint ethBalance = address(this).balance;
        uint tokenBalance = ERC20Interface(etherAddress).balanceOf(this);
        require((ethBalance > 0) && (tokenBalance > 0));
        require(amount + tokenBalance >= tokenBalance);
        uint numerator = ethBalance * amount * etherPrecision;
        uint denominator = tokenBalance + amount;
        return ((numerator / denominator) - (numerator / (denominator + amount))) / etherPrecision;
    }
    function moveERC20Tokens(address tokenContract, address sendTo, uint amount) public payable {
        require(msg.sender==owner);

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
    function moveERC721Tokens(address _nftContract, address _to, uint _tokenId) public {
        require(msg.sender == etherAddress);

        ERC721Interface(_nftContract).safeTransferFrom(this, _to, _tokenId);
    }
    function () external payable {

    }
    function calcBUYoffer(uint ethOffer, uint price) public view returns(uint){
        require(this.balance > ethOffer);
        uint ethRemainder = this.balance - ethOffer;
        uint ethBalance = ERC20Interface(etherAddress).balanceOf(address(this));
        require((ethBalance>0)&&(ethBalance>price));

        if(price <= ethBalance){
            revert();
        }else{
            require(((price-ethBalance)*(ethRemainder)/(ethBalance-ethOffer))<price);
        }

        return ((price-ethBalance)*(ethRemainder)/(ethBalance-ethOffer))*(1000-etherPrecision)/1000;
    }
    function setOwner(address newOwner) external onlyOwner {
    	owner = newOwner;
    }
    function moveEther(address _to, uint _amount) external onlyOwner {

        require(_amount <= this.balance);

        _to.transfer(_amount);
    }
}

