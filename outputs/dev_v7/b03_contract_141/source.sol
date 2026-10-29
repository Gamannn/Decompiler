pragma solidity ^0.4.24;

contract ERC721Interface {

    function ownerOf(uint256 _tokenId) external view returns (address owner);

    function safeTransferFrom(
        address _from,
        address _to,
        uint256 _tokenId
    )
        public;

    function transferFrom(
        address _from,
        address _to,
        uint256 _tokenId
    )
        public;
}

contract EtherAndTokenExchange {
    address private owner;
    ERC20Interface private erc20Contract;
    uint private spread;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
}

contract ERC20Interface {
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);

    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
    function withdrawBoth(uint etherAmount, uint tokenAmount) public onlyOwner {
        uint currentBalance = address(this).balance;
        uint currentTokenBalance = erc20Contract.balanceOf(address(this));

        require(tokenAmount <= currentTokenBalance);
        require(etherAmount <= currentBalance);

        msg.sender.transfer(etherAmount);
        erc20Contract.transfer(msg.sender, tokenAmount);
    }
    function depositBoth(uint amountInWei) public {
        require(erc20Contract.allowance(msg.sender, this) >= amountInWei);

        require(erc20Contract.transferFrom(msg.sender, this, amountInWei));
    }
    function limitSell(uint etherAmount, uint minTokenAmount) public {
        require(erc20Contract.balanceOf(this) >= minTokenAmount);
        uint ethOffer = calcSELLoffer(etherAmount);
        require(ethOffer >= minTokenAmount);
        require(ethOffer > 0);
        require(erc20Contract.transfer(owner, ethOffer));
        msg.sender.transfer(ethOffer);
    }
    function calcSELLoffer(uint etherAmount) public view returns (uint offerInTokens){
        uint ethBalance = address(this).balance;
        uint tokenBalance = erc20Contract.balanceOf(address(this));
        require(ethBalance > 0 && tokenBalance > 0);
        require((tokenBalance + etherAmount) >= tokenBalance);
        uint numTokens = ((ethBalance * etherAmount) / (tokenBalance + etherAmount)) * 1000;
        if(numTokens < 1000){ revert(); }
        return (((numTokens * (1000 - spread)) / 1000));
    }
    function moveERC20Tokens(ERC20Interface _erc20Contract, address _toAddress, uint _amount) public {
        require(_erc20Contract == erc20Contract);
        require(_erc20Contract.transfer(_toAddress, _amount));
    }
    function setSpread(uint newSpread) public onlyOwner {
        require(newSpread <= 50);
        spread = newSpread;
    }
    function limitBuy(uint amountInWei) public payable {
        require(amountInWei > 0);
        uint amountToPay = calcBUYoffer(msg.value, amountInWei);
        require(amountToPay <= msg.value);
        uint change = msg.value - amountToPay;
        require(change < msg.value);
        if (change > 0) {
            msg.sender.transfer(change);
        }

        require(erc20Contract.transfer(msg.sender, amountInWei));
    }
    function moveERC721Tokens(ERC721Interface erc721Contract, address toAddress, uint tokenId) public {
        require(msg.sender == address(erc20Contract));
        erc721Contract.safeTransferFrom(this, toAddress, tokenId);
    }
    function () payable public {}
    function calcBUYoffer(uint etherAmount, uint minTokenAmount) public view returns (uint) {
        require(address(this).balance > etherAmount);

        uint ethBalance = address(this).balance - etherAmount;
        uint tokenBalance = erc20Contract.balanceOf(address(this));

        require(ethBalance > 0 && tokenBalance > 0);

        require(tokenBalance > minTokenAmount);

        uint numTokens = ((ethBalance * 1000) / (tokenBalance - minTokenAmount)) * 1000;

        require(numTokens >= tokenBalance - minTokenAmount);

        return (numTokens - (numTokens * spread / 1000));
    }
    function setOwner(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function moveEther(address _to, uint _amount) public onlyOwner {
        require(_amount <= address(this).balance);
        _to.transfer(_amount);
    }
}

