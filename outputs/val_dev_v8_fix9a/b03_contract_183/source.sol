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
    event Finalized();
    using SafeMath for uint256;
    string public constant NAME = "SOFIN ICO";
    string public constant SYMBOL = "SOFIN";
    uint256 public constant DECIMALS = 18;
    uint256 public constant TOKEN_CREATION_CAP = 100000000 * (10 ** DECIMALS);
    uint256 public totalSupply;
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
    modifier onlyInactive() {
        require(!active);
        _;
    }
    modifier onlyMultiSigWallet() {
        require(msg.sender == multiSigWallet);
        _;
    }

    function () payable public onlyActive {
        require(msg.value > 0);

        uint256 tokensToBuy = msg.value.mul(10 ** DECIMALS) / oneTokenInWei;

        require(totalSupply.add(tokensToBuy) < TOKEN_CREATION_CAP);

        balanceOf[msg.sender] += tokensToBuy;
        totalSupply = totalSupply.add(tokensToBuy);

        Transfer(this, msg.sender, tokensToBuy);
        Transfer(0x0, msg.sender, tokensToBuy);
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
    function burn(uint256 _value) public {
        require(_value > 0);

        address burner = msg.sender;
        balanceOf[burner] = balanceOf[burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Transfer(burner, address(0), _value);
    }
    function finalize() external onlyMultiSigWallet {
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
    function mintTokens(address _to, uint256 _amount) external onlyMultiSigWallet {
        uint256 amountOfTokens = _amount.mul(10 ** DECIMALS);

        uint256 tokensLeftToMint = TOKEN_CREATION_CAP.sub(totalSupply);
        require(tokensLeftToMint >= amountOfTokens);

        balanceOf[_to] += amountOfTokens;
        totalSupply = totalSupply.add(amountOfTokens);

        TokenCreated(_to, amountOfTokens);
        Transfer(0, _to, amountOfTokens);
    }
    function TokenCreated(address _to, uint256 _amount) internal;
}

