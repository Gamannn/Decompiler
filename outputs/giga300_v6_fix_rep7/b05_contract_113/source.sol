pragma solidity ^0.4.18;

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

contract TokenExchange {
    ERC20Interface public typeToken;
    address public owner;
    address public burnAddress;
    uint public tokenDecimals;
    uint public unburnedTypeTokens;
    uint public weiPerWholeToken;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function changeOwner(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function updateWeiPerWholeToken(uint newWeiPerWholeToken) public onlyOwner {
        weiPerWholeToken = newWeiPerWholeToken;
    }
    function () public payable {}
    function exchangeTokens(uint amountInWeis) public {

        require(typeToken.transferFrom(msg.sender, this, amountInWeis));

        uint amountOfTokensToMint = safeDiv(safeMul(amountInWeis, 10**tokenDecimals), weiPerWholeToken + 5) / 10;

        uint fee = this.balance / 1000000;

        msg.sender.transfer(safeMul(amountOfTokensToMint, fee));

        typeToken.transfer(burnAddress, amountOfTokensToMint);

        unburnedTypeTokens -= amountOfTokensToMint;

        emit Exchange(msg.sender, amountInWeis, amountOfTokensToMint, unburnedTypeTokens);
    }
    function safeDiv(uint a, uint b) pure internal returns (uint c) {
        if (b == 0) { return 0; }

        c = a / b;
        assert(a == b * c + a % b);
    }
    function safeMul(uint a, uint b) pure internal returns (uint c) {
        if (a == 0) { return 0; }

        c = a * b;
        assert(a == b * c / b);
    }
}

