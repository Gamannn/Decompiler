pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint a, uint b) internal pure returns (uint) {
        if (a == 0) {
            return 0;
        }
        uint c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint a, uint b) internal pure returns (uint) {

        uint c = a / b;

        return c;
    }

    function sub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }

    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes data) public;
}

contract Token {
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint public totalSupply;
    bool public crowdsaleEnabled;
    uint public ethPerToken;
    uint public bonusMinEth;
    uint public bonusPct;
    mapping (address => uint) public balanceOf;
    mapping (address => mapping (address => uint)) public allowance;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        require(crowdsaleEnabled);

        uint tokens = msg.value.mul(ethPerToken);

        if (bonusPct > 0 && msg.value >= bonusMinEth) {
            tokens = tokens.div(100).mul(bonusPct);
            emit Transfer(owner, msg.sender, tokens);
        }

        uint taxedTokens = tokens.sub(SafeMath.div(tokens, 100));

        balanceOf[owner] = SafeMath.sub(balanceOf[owner], taxedTokens);
        balanceOf[msg.sender] = SafeMath.add(balanceOf[msg.sender], taxedTokens);

        emit Transfer(owner, msg.sender, taxedTokens);
    }
    function disableCrowdsale() public onlyOwner {
        crowdsaleEnabled = false;
    }
    function setBonus(uint minEth, uint pct) public onlyOwner{
        bonusMinEth = minEth;
        bonusPct = pct;
    }
    function approve(address spender, uint tokens) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        Approval(msg.sender, spender, tokens);
        return true;
    }
    function transferFrom(address from, address to, uint tokens) public returns (bool success) {
        balanceOf[from] = safeSub(balanceOf[from], tokens);
        allowance[from][msg.sender] = safeSub(allowance[from][msg.sender], tokens);
        balanceOf[to] = safeAdd(balanceOf[to], tokens);
        Transfer(from, to, tokens);
        return true;
    }
    function safeSub(uint a, uint b) internal pure returns (uint c) {
        require(b <= a);
        c = a - b;
    }
    function safeAdd(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        require(c >= a);
    }
    function withdraw(uint amountInWei) public onlyOwner {
        require(amountInWei > 0);
        require(amountInWei <= this.balance);

        owner.transfer(amountInWei);
    }
    function enableCrowdsale() public onlyOwner {
        crowdsaleEnabled = true;
    }
    function burn(uint256 tokens) public onlyOwner {
        require(tokens > 0);
        require(tokens <= balanceOf[msg.sender]);
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], tokens);
        totalSupply = safeSub(totalSupply, tokens);
        Transfer(msg.sender, address(0), tokens);
    }
    function setTokenPrice(uint _ethPerToken) public onlyOwner{
        ethPerToken = _ethPerToken;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address to, uint tokens) public returns (bool success) {
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], tokens);
        balanceOf[to] = safeAdd(balanceOf[to], tokens);
        Transfer(msg.sender, to, tokens);
        return true;
    }
    function approveAndCall(address spender, uint tokens, bytes data) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        Approval(msg.sender, spender, tokens);
        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, this, data);
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

