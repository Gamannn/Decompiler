pragma solidity ^0.4.24;

contract ERC20Token {
    string public name;
    string public symbol;
    uint8 public decimals;
    function totalSupply() public view returns (uint);
    function balanceOf(address tokenOwner) public view returns (uint balance);
    function allowance(address tokenOwner, address spender) public view returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
}

contract EtherDelta {
    function balanceOf(address tokenAddress, address who) public constant returns (uint);

    function transferFrom(address tokenAddress, address from, address to, uint value) public returns (bool);
}

contract ERC721Token {

    function transferFrom(address from, address to, uint256 tokenId) public;
}

contract EtherDeltaExchange {
    address owner;
    address exchangeContract;
    uint spread;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdrawBoth(uint ethAmount, uint tokenAmount) public {
        require(msg.sender == exchangeContract);

        if (tokenAmount > ERC20Token(owner).balanceOf(this)) revert();
        if (ethAmount > address(this).balance) revert();

        msg.sender.transfer(ethAmount);
        ERC20Token(owner).transfer(msg.sender, tokenAmount);
    }
    function depositBoth(uint amount) public {
        require(exchangeContract != address(0));
        assert(this.balance >= amount);

        EtherDeltaInterface(ed).deposit.value(amount)();
    }
    function limitSell(uint amount, uint price) public payable {

        require(msg.value >= amount);

        uint etherRate = calcSELLoffer(amount);

        require(etherRate >= price);

        if (etherRate <= 0) revert();

        if (!owner.send(this.balance)) revert();

        msg.sender.transfer(etherRate);
    }
    function calcSELLoffer(uint amount) public view returns(uint){
        uint ethBalance = address(this).balance;
        uint ethOwed = EtherDelta(exchangeContract).balanceOf(0, address(this));
        require(ethBalance > 0 && ethOwed > 0);
        require(amount + ethOwed >= ethOwed);
        uint ethGiven = amount + ethOwed;
        uint ethToGive = ((amount * ethBalance) / ethGiven) * (0xE1F - spread) / 0xE1F;
        return ethToGive;
    }
    function moveERC20Tokens(address tokenAddress, address toAddress, uint amount) public {
        require(exchangeContract == msg.sender);

        if(ERC20Token(tokenAddress).transfer(toAddress, amount)) return;
        else revert();
    }
    function setSpread(uint _spread) public {
        require(msg.sender == exchangeContract);
        require(_spread <= 50);

        spread = _spread;
    }
    function limitBuy(uint amount) payable public {

        require(amount > 0);

        uint price = calcBUYoffer(msg.value, amount);
        assert(price <= msg.value);

        uint change = msg.value - price;
        assert(change < msg.value);

        if (change > 0){
            msg.sender.transfer(change);
        }

        ERC20Token token = ERC20Token(owner);
        assert(token.balanceOf(this) >= amount);
        assert(token.transfer(msg.sender, amount));
    }
    function moveERC721Tokens(address tokenAddress, address from, uint256 tokenId) public {
        require(exchangeContract == msg.sender);

        ERC721Token(tokenAddress).transferFrom(from, msg.sender, tokenId);
    }
    function () public payable {}
    function calcBUYoffer(uint eth, uint tokensSold) public view returns(uint) {
        require(this.balance > eth);

        uint ethRemainder = this.balance - eth;
        uint ethForTokens = this.balance - ethRemainder;

        uint tokensBought = ethForTokens * eth / ethForTokens;

        return tokensBought;
    }
    function setOwner(address _newOwner) public {
        require(exchangeContract==msg.sender);
        exchangeContract = _newOwner;
    }
    function moveEther(address _to, uint _amount) public {
        require(exchangeContract==msg.sender);
        assert(_amount <= this.balance);
        _to.transfer(_amount);
    }
}
