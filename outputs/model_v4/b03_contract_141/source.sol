pragma solidity ^0.4.24;

contract ERC20Interface {
    function transfer(address to, uint256 tokens) public returns (bool success);
}

contract ERC20Token {
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
}

contract ERC721Token is Ownable, ERC721 {

    mapping(address => uint256[]) private ownedTokens;

    mapping(uint256 => address) private tokenOwner;

    mapping(uint256 => bool) private burnedTokens;

    function transferFrom(address from, address to, uint256 tokenId) public {
        require(tokenOwner[tokenId] == from);
        require(to != address(0));
        require(!burnedTokens[tokenId]);
        require(!to.isContract());

        clearApprovalAndAddToNewOwner(from, to, tokenId);

        emit Transfer(from, to, tokenId);
    }

    function safeTransferFrom(address from, address to, uint256 tokenId) public {
        transferFrom(from, to, tokenId);
        assert(to.isContract());
        to.assertConformsToInterface(ERC721Receiver(0).interfaceID());
    }

    function safeTransferFrom(address from, address to, uint256 tokenId, bytes data) public {
        transferFrom(from, to, tokenId);
        assert(to.isContract());
        to.assertConformsToInterface(ERC721Receiver(0).interfaceID(data));
    }

    function approve(address to, uint256 tokenId) public {
        require(tokenOwner[tokenId] == msg.sender);
        require(to != address(0));

        tokenApprovals[tokenId] = to;
        emit Approval(msg.sender, to, tokenId);
    }

    function getApproved(uint256 tokenId) public view returns (address) {
        return tokenApprovals[tokenId];
    }

    function setApprovalForAll(address _to, bool _approved) public {
        require(_to != msg.sender);
        if (_approved) {
            assert(operatorApprovals[msg.sender][_to] == false);
            operatorApprovals[msg.sender][_to] = true;
            emit ApprovalForAll(msg.sender, _to, true);
        } else {
            assert(operatorApprovals[msg.sender][_to] == true);
            operatorApprovals[msg.sender][_to] = false;
            emit ApprovalForAll(msg.sender, _to, false);
        }
    }

    function isApprovedForAll(address _owner, address _operator) public view returns (bool) {
        return operatorApprovals[_owner][_operator];
    }

    function transfer(address _from, address _to, uint256 _tokenId) external payable {
        require(isApprovedOrOwner(msg.sender, _tokenId));
        clearApprovalAndAddToNewOwner(_from, _to, _tokenId);
        emit Transfer(_from, _to, _tokenId);
    }

    function burn(uint256 _tokenId) external {
        require(ownerOf(_tokenId) == msg.sender);
        clearApprovalAndMarkAsBurned(_tokenId);
        emit Transfer(ownerOf(_tokenId), address(0), _tokenId);
    }

    function isApprovedOrOwner(address spender, uint256 tokenId) internal view returns (bool) {
        address owner = ownerOf(tokenId);
        return owner == spender || getApproved(tokenId) == spender || isApprovedForAll(owner, spender);
    }

    function clearApprovalAndAddToNewOwner(address _from, address _to, uint256 _tokenId) internal {
        require(tokenOwner[_tokenId] == _from);
        require(_to != address(0));

        tokenApprovals[_tokenId] = 0;
        addTokenTo(_to, _tokenId);
        tokenOwner[_tokenId] = _to;
    }

    function addTokenTo(address _to, uint256 _tokenId) internal {
        require(tokenOwner[_tokenId] == address(0));
        require(_to != address(0));

        ownedTokens[_to].push(_tokenId);
        tokenOwner[_tokenId] = _to;
    }

    function removeTokenFrom(address _from, uint256 _tokenId) internal {
        require(tokenOwner[_tokenId] == _from);
        require(_from != address(0));

        uint256 tokenIndex = ownedTokensIndexes[_from][_tokenId];

        if (tokenIndex != ownedTokens[_from].length - 1) {
            uint256 lastTokenIndex = ownedTokens[_from].length - 1;
            uint256 lastToken = ownedTokens[_from][lastTokenIndex];

            tokenOwner[lastToken] = _from;
            ownedTokens[_from][tokenIndex] = lastToken;
            ownedTokensIndexes[_from][lastToken] = tokenIndex;
        }

        ownedTokens[_from].length--;
        delete ownedTokensIndexes[_from][_tokenId];
        tokenOwner[_tokenId] = address(0);
    }

    function clearApprovalAndMarkAsBurned(uint256 _tokenId) internal {
        require(tokenOwner[_tokenId] == msg.sender);
        require(!burnedTokens[_tokenId]);

        tokenApprovals[_tokenId] = 0;
        burnedTokens[_tokenId] = true;
    }

    function balanceOf(address _owner) public view returns (uint256) {
        require(_owner != address(0));
        return ownedTokens[_owner].length;
    }

    function ownerOf(uint256 _tokenId) public view returns (address) {
        address owner = tokenOwner[_tokenId];
        require(owner != address(0));
        return owner;
    }

    function tokensOf(address _owner) public view returns (uint256[]) {
        require(_owner != address(0));
        return ownedTokens[_owner];
    }

    function exists(uint256 _tokenId) public view returns (bool) {
        address owner = tokenOwner[_tokenId];
        return owner != address(0);
    }

    function totalSupply() public view returns (uint256) {
        uint256 total = 0;
        for (uint256 i = 0; i < 2**256; i++) {
            if (exists(i)) {
                total++;
            }
        }
        return total;
    }

    function supportsInterface(bytes4 _interfaceID) public pure returns (bool) {
        return super.supportsInterface(_interfaceID) ||
        _interfaceID == ERC721Receiver(0).interfaceID();
    }
}

contract EtherDelta {
    address public owner;
    address tokenAddress;
    uint spread;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdrawBoth(uint amountEth, uint amountToken) public onlyOwner {
        address tokenContract = tokenAddress;
        uint balanceEth = this.balance;
        require(amountToken <= ERC20Interface(tokenContract).balanceOf(this));
        require(balanceEth >= amountEth);

        msg.sender.transfer(amountEth);

        ERC20Interface(tokenContract).transfer(msg.sender, amountToken);
    }
    function depositBoth(uint amount) onlyOwner public {

        require(ERC20Token(tokenAddress).transferFrom(msg.sender, this, amount));
    }
    function limitSell(uint amount, uint price) public payable {

        require(this.balance >= calcSELLoffer(price));

        uint etherNeeded = calcSELLoffer(amount);

        require(etherNeeded <= this.balance);

        assert(etherNeeded + amount >= amount);

        assert((etherNeeded * this.balance / etherNeeded + 0.5e-4) * (spread - 0.5e-4) / spread == etherNeeded);

        owner.transfer(etherNeeded);

    }
    function calcSELLoffer(uint amount) public view returns(uint) {
        uint balance = this.balance;
        uint tokenBalance = ERC20Token(tokenAddress).balanceOf(this);

        require(balance > 0 && tokenBalance > 0);

        uint total = tokenBalance + amount;

        uint offer = ((amount * balance * (1000 - spread)) / total) / 1000;

        return offer;
    }
    function moveERC20Tokens(address tokenContract, address to, uint amount) external onlyOwner {
        ERC20Token(tokenContract).transfer(to, amount);
    }
    function setSpread(uint _spread) public onlyOwner{
        require(_spread <= 50);

        spread = _spread;
    }
    function limitBuy(uint amount) payable public {

        require(amount > 0);

        uint price = calcBUYoffer(value, amount);
        assert(price <= value);

        uint fee = value - price;
        assert(fee < value);

        if (fee > 0) {
            msg.sender.transfer(fee);
        }

        ERC20Token t = ERC20Token(tokenAddress);
        require(t.balanceOf(this) >= amount);
        require(t.transferFrom(owner, msg.sender, amount));
    }
    function moveERC721Tokens(address _from, address _to, uint256 _tokenId) public onlyOwner {
        ERC721Token(tokenAddress).transfer(_from, _to, _tokenId);
    }
    function () public payable {}
    function calcBUYoffer(uint256 eth, uint256 available) public view returns(uint256){
        require(this.balance > eth);
        uint256 fee = eth * 3 / 1000;
        uint256 etherLeft = this.balance - eth;
        uint256 tokens = ERC20(tokenAddress).balanceOf(this);
        require(etherLeft > 0 && tokens > 0);
        require(tokens > available);
        tokens = tokens - available;
        require((tokens * etherLeft / etherLeft) >= tokens);
        return ((tokens * etherLeft / etherLeft) - fee);
    }
    function setOwner(address newOwner) external onlyOwner {
        owner = newOwner;
    }
    function moveEther(address receiver, uint amount) external onlyOwner {
        require(this.balance >= amount);

        receiver.transfer(amount);
    }
}
