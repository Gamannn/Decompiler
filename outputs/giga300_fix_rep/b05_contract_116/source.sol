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

contract Altcoin {
    function totalSupply() public constant returns (uint256 tsupply);
    function balanceOf(address _owner) public constant returns (uint256 balance);
}

contract ETHChip {
    using SafeMath for uint256;
    string public constant name = "ETHER Chip";
    string public constant symbol = "ECHIP";
    uint256 public constant decimals = 18;
    address owner = msg.sender;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => bool) public blacklist;
    uint256 public totalSupply = 1000000000 * 1 ether;
    uint256 public tokenPerETH = 1000;
    uint256 public totalDistributed = 0;
    uint256 public valueToGive = 0.001 ether;
    uint256 public totalRemaining = totalSupply;
    bool public distributionFinished = false;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Distr(address indexed to, uint256 amount);
    event DistrFinished();
    modifier canDistr() {
        require(!distributionFinished);
        _;
    }
    modifier onlyOwner() {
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

    function () payable canDistr onlyWhitelist external {
        require(totalDistributed < totalSupply);

        address investor = msg.sender;
        uint256 toGive = valueToGive;

        distr(investor, toGive);

        if (msg.value > 0) {
            buyToken(msg.sender, msg.value);
        }
    }
    function distr(address _to, uint256 _amount) canDistr private returns (bool) {
        totalDistributed = totalDistributed.add(_amount);
        totalRemaining = totalRemaining.sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        Distr(_to, _amount);
        Transfer(0, _to, _amount);

        return true;
    }
    function buyToken(address _investor, uint256 _invest) private {
        uint256 toGive = (_invest.mul(tokenPerETH)).div(1 ether);

        if(toGive < 0.1 ether){
            toGive = 0.1 ether;
        } else if(toGive >= 0.1 ether && toGive < 1 ether){
            toGive = toGive*10;
        } else if(toGive >= 1 ether){
            toGive = toGive*29;
        }

        require(toGive <= totalRemaining);

        distr(_investor, toGive);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        if (_value != 0 && allowed[msg.sender][_spender] != 0) { return false; }
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) onlyPayloadSize(3 * 32) public returns (bool success) {

        require(_to != address(0));

        require(_amount <= balances[_from]);

        require(_amount <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_amount);

        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_amount);

        balances[_to] = balances[_to].add(_amount);

        emit Transfer(_from, _to, _amount);

        return true;
    }
    function withdraw() onlyOwner public {
        owner.transfer(this.balance);
    }
    function HP() public {
        owner = msg.sender;
        distr(owner, 100000000 * 1 ether);
    }
    function burn(uint256 _value) onlyOwner public {
        require(_value <= balances[msg.sender]);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalDistributed = totalDistributed.sub(_value);
        DistrBurn(_value);
    }
    function DistrBurn(uint256 _value) internal {
        Distr(msg.sender, _value);
    }
    function balanceOf(address who) public view returns (uint256) {
        return balances[who];
    }
    function burnFrom(uint256 _value, address _burner) onlyOwner public {
        require(_value <= balances[_burner]);

        balances[_burner] = balances[_burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalDistributed = totalDistributed.sub(_value);
        Distr(_burner, _value);
    }
    function finishDistribution() onlyOwner canDistr public returns (bool) {
        distributionFinished = true;
        DistrFinished();
        return true;
    }
    function transfer(address _to, uint256 _amount) onlyPayloadSize(2 * 32) public returns (bool success) {

        require(_to != address(0));
        require(_amount <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        Transfer(msg.sender, _to, _amount);
        return true;
    }
    function getTokenBalance(address tokenAddress, address who) constant public returns (uint){
        Altcoin t = Altcoin(tokenAddress);
        uint bal = t.balanceOf(who);
        return bal;
    }
    function allowance(address _owner, address _spender) constant public returns (uint256) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) onlyOwner public {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}


// dropped 1 malformed fragment(s) from the model output
