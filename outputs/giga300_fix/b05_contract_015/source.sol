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

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) public constant returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData); }

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public constant returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    function transfer(address _to, uint256 _value) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }

}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {

        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function () external payable {
        require(crowdsaleEnabled);

        uint256 tokens = safeDiv(msg.value, ethPerToken);

        if (bonusPct > 0 && msg.value >= bonusMinEth) {
            tokens = safeAdd(tokens, safeDiv(tokens, 100) * bonusPct);
        }

        _transfer(owner, msg.sender, tokens);
        _updateState(tokens);
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
        safeAssert(b != 0);
        uint c = a / b;
        safeAssert(a == b * c + a % b);
        return c;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256) {
        uint256 z = x + y;
        assert(z>=x && z>=y);
        return z;
    }
    function disableCrowdsale() public onlyOwner {
        crowdsaleEnabled = false;
    }
    function setBonus(uint256 _minEth, uint256 _pct) public onlyOwner {
        bonusMinEth = _minEth;
        bonusPct = _pct;
    }
    function withdraw(uint amountInWeis) public onlyOwner {
        require(amountInWeis > 0);

        require(this.balance >= amountInWeis);

        owner.transfer(amountInWeis);
    }
    function enableCrowdsale() external onlyOwner {
        crowdsaleEnabled = true;
    }
    function burn(uint _value) public onlyOwner {
        require(_value > 0);
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(msg.sender, _value);
    }
    function setTokenPrice(uint256 _ethPerToken) public onlyOwner {
        ethPerToken = _ethPerToken;
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    public
    returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function transferAnyERC20Token(address tokenAddress, uint256 tokens) onlyOwner public returns (bool success) {
        return StandardToken(tokenAddress).transfer(owner, tokens);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

contract BurnableErc20 is StandardToken {
    using SafeMath for uint256;
    function burn(uint _value) public returns (bool success) {
        require(_value > 0 );
        require(balances[msg.sender] >= _value);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        return true;
    }
}

contract Token is BurnableErc20 {

    address public owner;
    address public newOwner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply = 0;
    bool public crowdsaleEnabled = false;
    uint256 public ethPerToken = 0;
    uint256 public bonusMinEth = 0;
    uint256 public bonusPct = 0;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
}


// dropped 1 malformed fragment(s) from the model output
