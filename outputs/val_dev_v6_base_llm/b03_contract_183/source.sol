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
    uint256 public constant TOKEN_CREATION_CAP = 100000000000000000000000000;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address public multiSigWallet;
    address public owner;
    bool public active = true;
    uint256 public oneTokenInWei;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Mint(address indexed to, uint256 amount);
    event Burn(address indexed burner, uint256 value);
    modifier canMint() {
        require(!isFinalized());
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyPayloadSize(uint numwords) {
        assert(msg.data.length == numwords * 32 + 4);
        _;
    }
    modifier onlyMultiSigWallet() {
        require(msg.sender == multiSigWallet);
        _;
    }
    modifier whenActive() {
        require(active);
        _;
    }
    modifier whenNotActive() {
        require(!active);
        _;
    }

    function isFinalized() public view returns (bool) {
        return false;
    }
    function () payable public whenActive {
        require(msg.value > 0);

        uint256 tokensToBuy = msg.value.mul(10 ** DECIMALS).div(oneTokenInWei);

        require(totalSupply.add(tokensToBuy) > totalSupply);

        balanceOf[msg.sender] += tokensToBuy;
        totalSupply = totalSupply.add(tokensToBuy);

        Mint(msg.sender, tokensToBuy);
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
    function withdraw() external onlyMultiSigWallet {
        multiSigWallet.transfer(this.balance);
    }
    function burn(uint256 _value) public {
        require(_value > 0);

        address burner = msg.sender;
        balanceOf[burner] = balanceOf[burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(burner, _value);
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
        emit Transfer(msg.sender, _to, _value);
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
    function mintTokens(address target, uint256 tokenAmount) external onlyMultiSigWallet {
        uint256 tokensToMint = tokenAmount.mul(1 ether);

        uint256 newTotalSupply = totalSupply.add(tokensToMint);

        require(newTotalSupply < TOKEN_CREATION_CAP);

        balanceOf[target] += tokensToMint;
        totalSupply = newTotalSupply;

        Mint(target, tokensToMint);
        Transfer(address(0), target, tokensToMint);
    }
}

