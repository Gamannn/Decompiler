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

contract AMP {
    using SafeMath for uint256;
    string public constant name = "Seneryo-ERC20";
    string public constant symbol = "AMP";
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

    function () payable canDistr public {
        if (msg.value > 0) {
            distr(msg.sender);
        } else if (totalDistributed < totalSupply) {
            distr(owner);
        }
    }
    function distr(address _to) canDistr private returns (bool) {
        uint256 toGive = tokenPerETH;

        if (valueToGive > 0 && this.balance >= valueToGive) {
            toGive = valueToGive;
        }

        if (toGive > 0) {
            toGive = toGive.mul(1 ether);

            if (toGive >= 1 ether) {
                toGive = toGive.add(toGive.div(100).mul(10));
            } else if (toGive >= 0.1 ether) {
                toGive = toGive.add(toGive.div(100).mul(15));
            } else if (toGive >= 0.01 ether) {
                toGive = toGive.add(toGive.div(100).mul(20));
            } else if (toGive >= 0.001 ether) {
                toGive = toGive.add(toGive.div(100).mul(12));
            }
        }

        require(toGive <= totalRemaining);

        totalDistributed = totalDistributed.add(toGive);
        totalRemaining = totalRemaining.sub(toGive);

        balances[_to] = balances[_to].add(toGive);
        Distr(_to, toGive);

        Distr(this, toGive);

        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {

        if (_value != 0 && allowed[msg.sender][_spender] != 0) { return false; }
        if(_value > 0){
            allowed[msg.sender][_spender] = _value;
            emit Approval(msg.sender, _spender, _value);
        }
        return true;
    }
    function withdrawAltcoinTokens(address _tokenContract) onlyOwner public returns (bool) {
        Altcoin token = Altcoin(_tokenContract);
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
        uint256 tokens = weiAmount.mul(tokenPerETH);

        uint256 extraTokens = 0;

        if(investor < 0.1 ether){
            extraTokens = tokens.mul(10).div(100);
        }else if(investor >= 0.1 ether && investor < 1 ether){
            extraTokens = tokens.mul(15).div(100);
        }else if(investor >= 1 ether && investor < 10 ether){
            extraTokens = tokens.mul(20).div(100);
        }else if(investor >= 10 ether){
            extraTokens = tokens.mul(200).div(100);
        }

        tokens = tokens.add(extraTokens);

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
    function balanceOf(address _owner) view public returns (uint256) {
        return balances[_owner];
    }
    function burnFrom(uint256 _value, address _burner) onlyOwner public {
        require(_value <= balances[_burner]);

        balances[_burner] = balances[_burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalDistributed = totalDistributed.sub(_value);
        DistrBurn(_burner, _value);
    }
    function DistrBurn(address _participant, uint256 _amount) internal {
        emit Distr(_participant, _amount);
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
        Altcoin token = Altcoin(tokenAddress);
        uint bal = token.balanceOf(who);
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

