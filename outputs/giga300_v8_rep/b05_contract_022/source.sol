pragma solidity ^0.4.22;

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

contract ForeignToken {
    function balanceOf(address _owner) constant public returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
}

contract DSWP {
    event DSWPFinishDistribution();
    function mint(uint256 a0, uint256 a1) internal { }
    using SafeMath for uint256;
    uint256 public totalSupply;
    address owner = msg.sender;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public blacklist;
    string public name = "DSWP";
    string public symbol = "DSWP";
    uint256 public decimals = 18;
    uint256 public totalDistributed = 0;
    uint256 public totalRemaining = totalSupply.sub(totalDistributed);
    uint256 public value = 0.001 ether;
    bool public distributionFinished = false;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event DSWPMinted(address indexed to, uint256 value);
    event DSWPBurned(address indexed burner, uint256 value);
    modifier canDistribute() {
        require(!distributionFinished);
        _;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyWhitelist() {
        require(blacklist[msg.sender] == false);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function getTokens() payable canDistribute onlyWhitelist public {
        uint256 tokens = 0;

        tokens = value.mul(msg.value) / 1000000000000000000;

        if (tokens > 0) {
            blacklist[msg.sender] = true;
        }

        if (totalRemaining < totalSupply) {
            distributionFinished = true;
        }

        tokens = tokens.div(100000);

        mint(this, tokens);
    }
    function approve(address spender, uint256 value)
        public
        returns (bool success)
    {
        if (value != 0 && allowance[msg.sender][spender] != 0) { return false; }
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) onlyPayloadSize(3 * 32) public returns (bool success) {

          require(_to != address(0));
    require(_value <= balanceOf[_from]);
    require(_value <= allowance[_from][msg.sender]);

    balanceOf[_from] = balanceOf[_from].sub(_value);
    allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
    balanceOf[_to] = balanceOf[_to].add(_value);
    emit Transfer(_from, _to, _value);

          return true;
      }
    function withdraw() onlyOwner public {
        uint256 etherBalance = address(this).balance;
        owner.transfer(etherBalance);
    }
    function burn(uint256 _value) onlyOwner public {
        require(_value <= balanceOf[msg.sender]);

        address burner = msg.sender;
        balanceOf[burner] = balanceOf[burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalDistributed = totalDistributed.sub(_value);
        emit DSWPBurned(burner, _value);
    }
    function finishDistribution() onlyOwner canDistribute public returns(bool) {
        distributionFinished = true;
        emit DSWPFinishDistribution();
        return true;
    }
    function transfer(address _to, uint256 _value)
    onlyPayloadSize(2 * 32)
    public
    returns (bool success) {
        require(_to != address(0));
        require(_value <= balanceOf[msg.sender]);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function getTokenBalance(address tokenAddress, address who) constant public returns (uint){
        ForeignToken t = ForeignToken(tokenAddress);
        uint bal = t.balanceOf(who);
        return bal;
    }
    function withdrawForeignTokens(address tokenAddress) onlyOwner public returns (bool) {
        ForeignToken t = ForeignToken(tokenAddress);
        uint256 amount = t.balanceOf(address(this));
        return t.transfer(owner, amount);
    }
    function transferOwnership(address newOwner) onlyOwner public {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}


// dropped 1 malformed fragment(s) from the model output
