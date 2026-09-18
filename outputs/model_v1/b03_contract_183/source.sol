pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract SOFIN_ICO {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    address public multiSigWallet;
    string public constant NAME = "SOFINE ICO";
    string public constant SYMBOL = "SOFIN";
    uint256 public constant DECIMALS = 18;
    uint256 public constant TOKEN_CREATION_CAP = 1743434343 ether;
    uint256 public oneTokenInWei;
    bool public active;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Finalized();
    modifier onlyOwner() {
        require(msg.sender == owner());
        _;
    }
    modifier onlyActive() {
        require(active);
        _;
    }
    modifier onlyMultiSigWallet() {
        require(msg.sender == multiSigWallet());
        _;
    }
    modifier onlyDuringICO() {
        require(!active);
        _;
    }
    modifier onlyAfterICO() {
        require(active);
        _;
    }

    function () payable external onlyDuringICO {
        require(msg.value > 0);

        uint256 tokens = msg.value.mul(oneTokenInWei).div(1 ether);

        require(totalSupply.add(tokens) <= TOKEN_CREATION_CAP);

        balances[msg.sender] = balances[msg.sender].add(tokens);
        totalSupply = totalSupply.add(tokens);

        emit Transfer(0, msg.sender, tokens);
        emit Approval(msg.sender, 0, tokens);
        emit Transfer(msg.sender, multiSigWallet, msg.value);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function withdraw() external onlyMultiSigWallet {
        multiSigWallet.transfer(this.balance);
    }
    function burn(uint256 _value) public {
        require(_value > 0);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        emit Transfer(msg.sender, address(0), _value);
    }
    function finalize() external onlyMultiSigWallet {
        active = false;
        emit Finalized();
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function balanceOf(address tokenOwner) public view returns (uint256 balance) {
        return balances[tokenOwner];
    }
    function owner() public view returns (address) {
        return multiSigWallet;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function setTokenPriceInWei(uint256 newOneTokenInWei) external onlyMultiSigWallet {
        oneTokenInWei = newOneTokenInWei;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function mintTokens(address beneficiary, uint256 amount) external onlyMultiSigWallet {
        amount = amount.mul(DECIMALS);
        totalSupply = totalSupply.add(amount);
        assert(totalSupply <= TOKEN_CREATION_CAP);

        balances[beneficiary] = balances[beneficiary].add(amount);
        emit Transfer(beneficiary, address(this), amount);
        emit Transfer(address(0), beneficiary, amount);
    }
}
