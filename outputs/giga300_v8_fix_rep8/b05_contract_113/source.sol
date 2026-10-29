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

contract BurnableTokenExchange {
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
    function updateWeiPerWholeToken(uint _weiPerWholeToken) public onlyOwner {
        weiPerWholeToken = _weiPerWholeToken;
    }
    function () payable {}
    function exchangeTokens(uint amount) public {

        require(typeToken.transferFrom(msg.sender, this, amount));

        uint valueToSend = mul(amount, weiPerWholeToken)/10**tokenDecimals + ((this.balance/1000000000000000000)*amount)/(10*unburnedTypeTokens);

        msg.sender.transfer(valueToSend);

        typeToken.transfer(burnAddress, amount);

        unburnedTypeTokens -= amount;

        ExchangeTokens(msg.sender, valueToSend, unburnedTypeTokens);
    }
    function mul(uint a, uint b) internal pure returns (uint) {
        if (a == 0) {
            return 0;
        }
        uint c = a * b;
        assert(c / a == b);
        return c;
    }
}

