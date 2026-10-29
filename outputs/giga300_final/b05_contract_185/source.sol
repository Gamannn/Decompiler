pragma solidity ^0.4.18;

contract e93Standard {
    function transfer(address to, uint tokens);
    function transferFrom(address from, address to, uint tokens);
    function balanceOf(address tokenOwner);
    function allowance(address tokenOwner, address spender);
}

contract e93Token is e93Standard {
    function createTokens();
}

contract e93ICO {
    uint256 public totalSupply;
    uint256 public maxSupply;
    bool public optionsSet;
    address public owner;
    string public name = "e93 Token";
    string public symbol = "e93";
    uint8 public decimals = 18;
    uint256 public RATE = 1000;
    bool public open;
    e93Token public e93Contract;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function setE93ContractAddress(address addr) public {
        require((msg.sender == 0x3A31Ac87092909AF0E01B4D8FC6E03157E91F4BB) || (msg.sender == 0x44Fc32C2A5D18700284CC9E0E2DA3AD83E9A6C5D));
        e93Contract = e93Token(addr);
    }
    function transferFrom(address from, address to, uint256 tokens) public returns (bool success) {
        require(allowance[from][msg.sender] >= tokens && balanceOf[from] >= tokens && tokens > 0);

        balanceOf[from] = sub(balanceOf[from], tokens);
        balanceOf[to] = add(balanceOf[to], tokens);
        allowance[from][msg.sender] = sub(allowance[from][msg.sender], tokens);
        Transfer(from, to, tokens);
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function add(uint256 a, uint256 b) internal pure returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function withdraw() public {

        uint256 payout = safeDiv(balanceOf[msg.sender], maxSupply) * this.balance;
        balanceOf[msg.sender] = sub(balanceOf[msg.sender], totalSupply);

        msg.sender.transfer(payout);
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
        safeAssert(b > 0 && (a / b) == a / b);
        return a / b;
    }
    function safeAssert(bool assertion) internal pure {
        if (!assertion) throw;
    }
    function close() public {
        require((msg.sender == 0x3A31Ac87092909AF0E01B4D8FC6E03157E91F4BB) || (msg.sender == 0x44Fc32C2A5D18700284CC9E0E2DA3AD83E9A6C5D));
        open = false;
    }
    function topup() public payable {}
    function contractBalance() public constant returns (uint256 balance) {
        return this.balance;
    }
    function start(uint256 newMaxSupply, uint256 newRate) public onlyOwner {
        if (!optionsSet) {
            maxSupply = newMaxSupply;
            RATE = newRate;
            optionsSet = true;
        }

        open = true;
    }
    function transfer(address to, uint256 tokens) public returns(bool success) {
        require(balanceOf[msg.sender] >= tokens && tokens > 0);

        balanceOf[msg.sender] = sub(balanceOf[msg.sender], tokens);
        balanceOf[to] = add(balanceOf[to], tokens);
        Transfer(msg.sender, to, tokens);
        return true;
    }
    function checkPayout() public constant returns (uint256 payout) {
        return safeDiv(contractBalance(), balanceOf[msg.sender]);
    }
    function createTokens() payable {

        require(msg.value > 0);

        require(open == true);

        uint256 tokens = mul(msg.value, RATE);

        if ((add(totalSupply, tokens)) <= maxSupply){

            totalSupply = add(totalSupply, tokens);
            balanceOf[msg.sender] = add(balanceOf[msg.sender], tokens);
            msg.sender.transfer(msg.value);
            owner.transfer(mul(msg.value, 1));
        } else {

            tokens = sub(maxSupply, totalSupply);
            totalSupply = maxSupply;
            balanceOf[msg.sender] = add(balanceOf[msg.sender], tokens);
            msg.sender.transfer(tokens / RATE);
            owner.transfer(sub(msg.value, tokens / RATE));
        }

    }
    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
}
