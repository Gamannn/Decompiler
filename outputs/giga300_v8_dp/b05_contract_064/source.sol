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

contract SofinToken {
    function Mint(address _to, uint256 amount) public;
    event Finalized();
    using SafeMath for uint256;
    string public constant name = "SOFIN";
    string public constant symbol = "SOFIN";
    uint256 public constant decimals = 18;
    uint256 public constant token_creation_cap = 1000000000 * 10**decimals;
    uint256 public totalSupply = 0;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address public multiSigWallet;
    address public owner;
    bool public active = false;
    uint256 public oneTokenInWei = 1 finney;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyActive() {
        require(active);
        _;
    }

    function () payable public {
        buyTokens();
    }
    function buyTokens() internal onlyActive payable {
        require(msg.value > 0);

        uint256 amount = msg.value.mul(10 ** decimals).div(oneTokenInWei);
        require(totalSupply.add(amount) < token_creation_cap);

        balanceOf[msg.sender] += amount;
        totalSupply = totalSupply.add(amount);

        Transfer(this, msg.sender, amount);
        Transfer(0x0, msg.sender, amount);
        Transfer(msg.sender, this, msg.value);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        var _allowance = allowance[_from][msg.sender];

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        allowance[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function withdraw() external onlyOwner {
        multiSigWallet.transfer(this.balance);
    }
    function burn(uint256 _amount) public {
        require(_amount > 0);

        address sender = msg.sender;
        balanceOf[sender] = balanceOf[sender].sub(_amount);
        totalSupply = totalSupply.sub(_amount);
        Transfer(sender, 0, _amount);
    }
    function finalize() external onlyOwner {
        active = false;
        Finalized();
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowance[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowance[msg.sender][_spender] = 0;
        } else {
            allowance[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setTokenPriceInWei(uint256 _oneTokenInWei) external onlyOwner {
        oneTokenInWei = _oneTokenInWei;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowance[msg.sender][_spender] = allowance[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function mintTokens(address _to, uint256 _amount) external onlyOwner {
        uint256 amount = _amount.mul(10 ** decimals);

        uint256 newTotalSupply = totalSupply.add(amount);
        require(newTotalSupply < token_creation_cap);

        balanceOf[_to] += amount;
        totalSupply = newTotalSupply;

        Mint(_to, amount);
        Transfer(address(0), _to, amount);
    }
}

