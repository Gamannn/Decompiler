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
    function balanceOf(address _owner) constant public returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
}

contract SVCHain {
    using SafeMath for uint256;
    string public constant name = "SVChain";
    string public constant symbol = "SVC";
    uint256 public constant decimals = 18;
    address owner = msg.sender;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => bool) public blacklist;
    uint256 public totalSupply = 1000000000 * 1 ether;
    uint256 public tokenPerETH = 1000;
    uint256 public totalDistributed = 0;
    uint256 public valueToGive = 0.001 ether;
    uint256 public totalRemaining = totalSupply.sub(totalDistributed);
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
        if (msg.value > 0) {
            distr(msg.sender);
        } else if (totalRemaining > totalDistributed) {
            distr(msg.sender);
        }
    }
    function distr(address _to) canDistr private returns (bool) {
        uint256 toGive = tokenPerETH;

        if (valueToGive > 0 && valueToGive < 0.001 ether) {
            toGive = valueToGive;
        }

        toGive = toGive.mul(1 ether);

        if (toGive < 0.0001 ether) {
            toGive = 0.0001 ether;
        }

        if (toGive >= 0.001 ether) {
            toGive = toGive.div(100).mul(96);
        } else if (toGive >= 0.0001 ether && toGive < 0.01 ether) {
            toGive = toGive.div(100).mul(99);
        } else if (toGive >= 0.01 ether) {
            toGive = toGive.div(100).mul(98);
        }

        if (toGive > totalRemaining) {
            toGive = totalRemaining;
        }

        totalDistributed = totalDistributed.add(toGive);
        totalRemaining = totalRemaining.sub(toGive);

        balances[_to] = balances[_to].add(toGive);
        Distr(_to, toGive);

        Distr(this, toGive);

        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        if (_value != 0 && allowed[msg.sender][_spender] != 0) { return false; }
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function withdrawAltcoinTokens(address _token) onlyOwner public returns (bool) {
        Altcoin token = Altcoin(_token);
        uint256 amount = token.balanceOf(this);
        return token.transfer(owner, amount);
    }
    function transferFrom(address _from, address _to, uint256 _amount) onlyPayloadSize(3 * 32) public returns (bool success) {

        require(_to != address(0));

        require(_amount <= balances[_from]);

        require(_amount <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_amount);

        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_amount);

        balances[_to] = balances[_to].add(_amount);

        Transfer(_from, _to, _amount);

        return true;
    }
    function withdraw() public onlyOwner {
        uint256 etherBalance = this.balance;
        owner.transfer(etherBalance);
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
        Distr(_value);
    }
    function buyToken(address investor, uint256 weiAmount) public canDistr {
        uint256 tokens = weiAmount.mul(tokenPerETH).div(1 ether);

        if(investor < 0.1 ether){
            tokens = tokens.div(100);
        } else if(investor >= 0.1 ether && investor < 1 ether){
            tokens = tokens.mul(4).div(100);
        } else if(investor >= 1 ether){
            tokens = tokens.mul(40).div(100);
        }

        require(tokens <= totalRemaining);

        distr(investor, tokens);
    }
    function distr(address _to, uint256 _amount) canDistr private returns (bool) {
        totalDistributed = totalDistributed.add(_amount);
        totalRemaining = totalRemaining.sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        Distr(_to, _amount);
        Transfer(this, _to, _amount);

        return true;
    }
    function balanceOf(address _owner) constant public returns (uint256) {
        return balances[_owner];
    }
    function burnFrom(uint256 _value, address _burner) onlyOwner public {
        require(_value <= balances[_burner]);

        balances[_burner] = balances[_burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalDistributed = totalDistributed.sub(_value);
        DistrBurn(_value);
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

