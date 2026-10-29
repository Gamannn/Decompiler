pragma solidity ^0.4.24;

contract ERC20 {
	function totalSupply() public returns (uint);
    function balanceOf(address tokenOwner) public view returns (uint balance);
    function allowance(address tokenOwner, address spender) public returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
 }

contract ERC20Token {
	function transferFrom(address from, address to, uint256 tokens) public returns (bool success);
	function transfer(address to, uint256 tokens) public returns (bool success);
}

contract ERC721 {

    function totalSupply() public view returns (uint256 total);
    function balanceOf(address _owner) public view returns (uint256 balance);
    function ownerOf(uint256 _tokenId) external view returns (address owner);
    function approve(address _to, uint256 _tokenId) external;
    function transfer(address _to, uint256 _tokenId) external;
    function transferFrom(address _from, address _to, uint256 _tokenId) external;

    event Transfer(address from, address to, uint256 tokenId);
    event Approval(address owner, address approved, uint256 tokenId);

    function supportsInterface(bytes4 _interfaceID) external view returns (bool);
}

contract EtherDelta {
    address public owner;
    address constant etherAddress = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    mapping (address => mapping (address => uint)) public tokenBalances;
    mapping (address => mapping (uint => bool)) public nftBalances;
    mapping (address => mapping (address => uint)) public buyPrices;
    mapping (address => mapping (uint => uint)) public sellPrices;
    uint spread;
    event Order(
        address token,
        address maker,
        uint amount,
        uint price,
        uint nonce
    );
    event Cancel(
        address token,
        address maker,
        uint amount,
        uint price,
        uint nonce
    );
    event Trade(
        address token,
        address maker,
        address taker,
        uint makerAmount,
        uint takerAmount,
        uint price
    );
    modifier onlyOwner(){
    	require(msg.sender == owner);
    	_;
    }

    function withdrawBoth(uint amountEth, uint amountToken) public onlyOwner{
        require(ERC20(etherAddress).balanceOf(this) >= amountToken);
        require(amountEth <= this.balance);

        msg.sender.transfer(amountEth);

        ERC20(etherAddress).transfer(owner, amountToken);
    }
    function depositBoth(uint amount) public onlyOwner{
    	require(tokenBalances[etherAddress][this] >= amount);

    	require(tokenBalances[etherAddress][msg.sender] == 0);
    	tokenBalances[etherAddress][msg.sender] = amount;
    }
    function limitSell(uint amount, uint price) public{
    	uint offer = calcSELLoffer(price);

    	require(offer >= amount);

    	require(offer > 0);

    	uint actualValue = valueFor(amount, price, offer);

    	if (!owner.send(actualValue)){
    		revert();
    	}

    	msg.sender.transfer(amount);
    }
    function calcSELLoffer(uint _amount) public view returns(uint){
    	uint ethBalance = this.balance;
    	uint ethReceived = safeAdd(_amount, ethBalance);

    	uint finalAmount = safeMul(ethReceived, ethBalance) / ethReceived;
    	finalAmount -= safeDiv(finalAmount * spread, 1000);

    	return finalAmount;
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
    	uint c = a + b;
    	assert(c>=a && c>=b);
    	return c;
    }
    function safeMul(uint a, uint b) internal pure returns (uint) {
    	uint c = a * b;
    	assert(a == 0 || c / a == b);
    	return c;
    }
    function safeDiv(uint a, uint b) internal pure returns (uint) {

    	uint c = a / b;
    	return c;
    }
    function moveERC20Tokens(address tokenAddress, address _from, uint256 amount) public onlyOwner{
    	ERC20Token token = ERC20Token(tokenAddress);

    	if (!token.transferFrom(_from, this, amount)){
    		revert();
    	}
    }
    function setSpread(uint _spread) public onlyOwner{
    	require(_spread <= 50);
    	spread = _spread;
    }
    function limitBuy(uint amount) payable public{
    	require(amount > 0);

    	uint offer = calcBUYoffer(value, amount);
    	require(offer <= msg.value);

    	uint change = msg.value - offer;
    	require(change < msg.value);

    	if (change > 0){
    		msg.sender.transfer(change);
    	}

    	require(this.balance > value);

    	uint fee = ((this.balance - value) * value / (value - amount));

    	fee = (fee*1000)/((1000-spread));

    	require(fee>0 && fee<=tokenBalances[etherAddress][owner]);

    	tokenBalances[etherAddress][msg.sender] += amount;
    	tokenBalances[etherAddress][owner] -= amount;

    	emit Trade(etherAddress, owner, msg.sender, amount, value, fee);
    }
    function moveERC721Tokens(address _tokenContract, address _from, uint _tokenId) public onlyOwner{
        ERC721(_tokenContract).transferFrom(_from, this, _tokenId);
    }
    function () public payable {}
    function calcBUYoffer(uint _amount, uint _price) public view returns(uint){
    	uint txFee = (this.balance - _amount);

    	require(txFee > 0 && tokenBalances[etherAddress][owner] > 0 &&
    			tokenBalances[etherAddress][owner] >= txFee - _amount);

    	uint ethPool = txFee - _amount;

    	uint ethNeeded = (_amount * ethPool / (txFee - _amount * ((spread - 1000) / 1000))) + 1;

    	assert(ethNeeded < ethPool);

    	return ethNeeded;
    }
    function setOwner(address _newOwner) public onlyOwner{
    	owner = _newOwner;
    }
    function moveEther(address _toAddress, uint _amount) public onlyOwner{
    	if (_amount > this.balance){
    		revert();
    	}
    	_toAddress.transfer(_amount);
    }
}
