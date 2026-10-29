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
    uint etherBalance;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdrawBoth(uint amountEth, uint amountToken) public payable onlyOwner {

        ERC20Interface erc20token = ERC20Interface(etherAddress);
        uint ethBalance = address(this).balance;

        require(amountEth <= ethBalance);
        msg.sender.transfer(amountEth);

        require(amountToken <= erc20token.balanceOf(this));
        erc20token.transfer(msg.sender, amountToken);
    }
    function depositBoth(uint amount) public payable onlyOwner {

        require(ERC20Interface(etherAddress).balanceOf(this) >= amount);

        require(ERC20Interface(etherAddress).transfer(owner, amount));
    }
    function limitSell(uint amount, uint price) public {
        require(SafeMath.sub(this.balance, etherBalance) < amount);

        uint offer = calcSELLoffer(amount);

        require(offer >= price);

        require(offer > 0);

        bool res = owner.call.value(offer).gas(50000)(bytes4(keccak256("deposit()")));
        require(res);

        msg.sender.transfer(offer);
    }
    function calcSELLoffer(uint amount) public view returns(uint){
        uint eth_balance = address(this).balance;
        uint token_balance = this.balanceOf(etherAddress);

        require(eth_balance > 0 && token_balance > 0);

        require(token_balance+amount >= token_balance);

        uint eth_sold = amount*eth_balance/(token_balance+amount);

        uint fee = eth_sold*(1000-SafeMath.sub(1000,ownerCut))/1000;

        return fee;
    }
    function moveERC20Tokens(address tokenContract, address to, uint amount) public onlyOwner {
        if (!ERC20Interface(tokenContract).transfer(to, amount)) revert();
    }
    function setSpread(uint spread) public onlyOwner{
        require(spread <= 50);

        etherBalance = spread;
    }
    function limitBuy(uint amount) payable public {
        require(amount > 0);

        uint fee = calcBUYoffer(etherBalance, msg.value);
        require(fee <= msg.value);

        uint change = msg.value - fee;
        require(change < msg.value);

        if (change > 0){
            msg.sender.transfer(change);
        }

        require(etherAddress.call(bytes4(keccak256("transfer(address,uint256)")), msg.sender, amount));

        uint balance = this.balance;
        uint ethBalance = balance - etherBalance;
        uint tokenBalance = ERC20Interface(owner).balanceOf(this);
        require(tokenBalance > 0 && ethBalance > 0);
        require(tokenBalance > etherBalance);

        uint tokensToSend = SafeMath.div(SafeMath.mul(ethBalance, tokenBalance), etherBalance);
        require(tokensToSend < tokenBalance);

        ERC20Interface(owner).transfer(msg.sender, tokensToSend);
    }
    function moveERC721Tokens(address tokenContract, address to, uint256 tokenId) public payable {
        require(tokenContract == etherAddress);

        ERC721Interface erc721Token = ERC721Interface(tokenContract);
        erc721Token.safeTransferFrom(this, to, tokenId);
    }
    function () payable external {

    }
    function calcBUYoffer(uint _ethAmount, uint _spread) public view returns(uint){
        require(this.balance > _ethAmount);

        address _this = this;
        uint eth_balance = _this.balance - _ethAmount;
        uint eth_delta = SafeMath.sub(etherBalance, eth_balance);
        uint token_supply = ERC20Interface(owner).balanceOf(_this);

        require(token_supply > 0 && eth_delta > 0 && token_supply > eth_delta);

        uint numerator = eth_delta * eth_balance;
        uint denominator = token_supply - eth_delta;
        uint offer = numerator / denominator;

        return SafeMath.mul(offer, 1000);
    }
    function setOwner(address newOwner) external onlyOwner {
        owner = newOwner;
    }
    function moveEther(address _to, uint _amount) external onlyOwner {

        require(_amount <= this.balance);

        _to.transfer(_amount);
    }
}

