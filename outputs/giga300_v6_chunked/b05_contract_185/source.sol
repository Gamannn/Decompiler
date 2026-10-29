pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract E93Token {
    uint256 public totalSupply;
    uint256 public maxSupply;
    bool public optionsSet;
    address public owner;
    string public name = "Ethereum93";
    string public symbol = "ETH93";
    uint8 public decimals = 18;
    uint256 public RATE = 1000000000000000000;
    bool public open;
    address public e93Contract;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setE93ContractAddress(address _e93Contract) public {
        require((msg.sender == 0x3A31Ac87092909AF0E01B4d8FC6e03157E91F4BB) || (msg.sender == 0x44Fc32C2A5D18700284CC9e0E2DA3AD83E9A6C5D));
        e93Contract = _e93Contract;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(allowance[_from][msg.sender] >= _value && balanceOf[_from] >= _value && _value > 0);

        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function withdraw() external {

        uint256 payout = safeMul(contractBalance(), balanceOf[msg.sender]);

        uint256 fee = safeDiv(payout, 100);

        totalSupply = safeSub(totalSupply, balanceOf[msg.sender]);
        balanceOf[msg.sender] = 0;

        msg.sender.transfer(payout - fee);

    }
    function close() external {
        require((msg.sender == 0x3A31Ac87092909AF0E01B4D8FC6e03157E91F4BB) || (msg.sender == 0x44Fc32C2A5D18700284CC9E0E2DA3AD83E9A6C5D));
        open = false;
    }
    function topup() external payable {

    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b > 0);
        uint256 c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function contractBalance() constant external returns (uint256 amount) {
        return this.balance;
    }
    function start(uint256 newMaxSupply, uint256 newRate) onlyOwner public {
        if(optionsSet == false) {
            maxSupply = newMaxSupply;
            RATE = newRate;
            optionsSet = true;
        }

        open = true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender] >= _value && _value > 0);

        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function checkPayout() constant public returns (uint256 payoutAmount) {
        return SafeMath.div(SafeMath.mul(this.balance, balanceOf[msg.sender]), maxSupply);
    }
    function createTokens() payable public {
        require(msg.value > 0);
        require(open == true);

        uint256 tokens = msg.value.mul(RATE);
        uint256 checkedSupply = SafeMath.add(totalSupply, tokens);

        if(checkedSupply > maxSupply){

            uint256 diff = maxSupply.sub(totalSupply);
            totalSupply = maxSupply;
            balanceOf[msg.sender] = SafeMath.add(balanceOf[msg.sender],diff);
            msg.sender.transfer(msg.value.diff(diff));

            owner.transfer(SafeMath.div(msg.value,100));
        }else{
            totalSupply = checkedSupply;
            balanceOf[msg.sender] = SafeMath.add(balanceOf[msg.sender],tokens);
            owner.transfer(msg.value);
        }
    }
}

