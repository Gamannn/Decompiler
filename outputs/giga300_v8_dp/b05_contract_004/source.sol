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

contract SendingEurToken {
    event DistrFinished();
    event Approval(address indexed owner, address indexed spender, uint256 value);
    using SafeMath for uint256;
    uint256 public totalSupply;
    address owner = msg.sender;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public blacklist;
    string public constant name = "SendingerEurToken";
    string public constant symbol = "SENE";
    uint public constant decimals = 18;
    uint256 public totalDistributed = 0;
    uint256 public totalRemaining = totalSupply.sub(totalDistributed);
    uint256 public value = 1000000000000000000;
    bool public distributionFinished = false;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    modifier canTransfer(address _sender, uint256 _value) {
        require(!blacklist[_sender]);
        _;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier canDistr {
        require(!distributionFinished);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function () external payable {
       getTokens();
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {

        if (_value != 0 && allowance[msg.sender][_spender] != 0) { return false; }
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) onlyPayloadSize(3 * 32) public returns (bool success) {

          require(_to != address(0));
    require(balanceOf[_from] >= _amount);
          require(allowance[_from][msg.sender] >= _amount);

          balanceOf[_from] = balanceOf[_from].sub(_amount);
          allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_amount);
          balanceOf[_to] = balanceOf[_to].add(_amount);
          emit Transfer(_from, _to, _amount);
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
        emit Burn(burner, _value);
    }
    function finishDistribution() onlyOwner canDistr public returns (bool) {
        distributionFinished = true;
        emit DistrFinished();
        return true;
    }
    function transfer(address _to, uint256 _value) onlyPayloadSize(2 * 32) public returns (bool success) {

        require(_to != address(0));
        require(_value <= balanceOf[msg.sender]);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function getTokens() payable canDistr canTransfer(msg.sender, value) public {
        uint256 toGive = value;

        if (toGive > totalRemaining) toGive = totalRemaining;

        if (toGive <= 0) revert();

        distr(msg.sender, toGive);

        if (totalDistributed >= totalSupply) {
            distributionFinished = true;
        }

        totalRemaining = totalRemaining.sub(toGive);
    }
    function distr(address _to, uint256 _amount) canDistr private returns (bool) {
        totalDistributed = totalDistributed.add(_amount);
        totalRemaining = totalRemaining.sub(_amount);
        balanceOf[_to] = balanceOf[_to].add(_amount);
        emit Transfer(address(0), _to, _amount);
        emit Transfer(owner, _to, _amount);

        if (totalDistributed >= totalSupply) {
            distributionFinished = true;
        }

        return true;
    }
    function getTokenBalance(address tokenAddress, address who) constant public returns (uint){
        ForeignToken t = ForeignToken(tokenAddress);
        uint bal = t.balanceOf(who);
        return bal;
    }
    function withdrawForeignTokens(address _tokenContract) onlyOwner public returns (bool) {
        ForeignToken token = ForeignToken(_tokenContract);
        uint256 amount = token.balanceOf(address(this));
        return token.transfer(owner, amount);
    }
    function transferOwnership(address newOwner) onlyOwner public {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

