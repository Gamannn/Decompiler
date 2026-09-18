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

contract SofinICO {
    using SafeMath for uint256;
    string public constant NAME = "SOFIN ICO";
    string public constant SYMBOL = "SOFIN";
    uint256 public constant DECIMALS = 18;
    uint256 public constant TOKEN_CREATION_CAP = 100000000000000000000000000;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    address public multiSigWallet;
    address public owner;
    bool public active = false;
    uint256 public oneTokenInWei;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyActive() {
        require(active);
        _;
    }
    modifier onlyInactive() {
        require(!active);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }
    event Burn(address indexed _burner, uint256 _value);

    function () payable external onlyActive onlyPayloadSize(0) {
        require(msg.value > 0);

        uint256 tokens = msg.value.mul(oneTokenInWei).div(1 ether);

        require(totalSupply.add(tokens) < TOKEN_CREATION_CAP);

        balances[msg.sender] += tokens;
        totalSupply = totalSupply.add(tokens);

        emit Transfer(this, msg.sender, tokens);
        emit Transfer(0x0, msg.sender, tokens);
        emit MintTokens(msg.sender, tokens);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) external returns (bool success) {
        require(_to != address(0));
        var allowance = allowed[_from][msg.sender];
        balances[_from] = balances[_from].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        allowed[_from][msg.sender] = allowance.sub(_amount);
        Transfer(_from, _to, _amount);
        return true;
    }
    function withdraw() external onlyOwner {
        multiSigWallet.transfer(this.balance);
    }
    function burn(uint256 _amount) external {
        require(_amount > 0);

        balances[msg.sender] = balances[msg.sender].sub(_amount);
        totalSupply = totalSupply.sub(_amount);
        Burn(msg.sender, _amount);
    }
    function finalize() external onlyOwner {
        active = false;
        Finalized();
    }
    function decreaseApproval (address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setTokenPriceInWei(uint256 _oneTokenInWei) external onlyOwner {
        oneTokenInWei = _oneTokenInWei;
    }
    function increaseApproval (address _spender, uint _addedValue) public returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function mintTokens(address _receiver, uint256 _amount) external onlyOwner {
        uint256 amount = _amount.mul(1 ether);

        uint256 newTotalSupply = totalSupply.add(amount);

        require(newTotalSupply < TOKEN_CREATION_CAP);

        balances[_receiver] += amount;
        totalSupply = newTotalSupply;

        emit Approval(this, _receiver, amount);
        emit Transfer(0x0, _receiver, amount);
    }
}
