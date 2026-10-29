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

contract GLXCoin {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    address public owner;
    string public constant name = "GLXCoin";
    string public constant symbol = "GLX";
    uint8 public constant decimals = 18;
    bool public emergencyFlag = false;
    uint256 public constant tokenPreSaleRate = 875;
    uint256 public constant tokenCrowdsaleRate = 700;
    uint256 public constant minTokenPurchaseAmount = 1 finney;
    uint256 public constant tokenCreationPreSaleCap = 100000000000000000000000000;
    uint256 public constant tokenCreationCap = 400000000000000000000000000;
    string public version = 'v1';
    uint256 public fundingStartBlock;
    uint256 public fundingEndBlock;
    uint256 public finalBlockNumber;
    address public constant ethFundDeposit = 0xee9B66740ECF1A3E583E61b66C5B8563882B5D12;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Mint(address indexed to, uint256 amount);
    event Burn(address indexed burner, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function () external payable {
        buyToken();
    }
    function emergencyToggle() external onlyOwner {
        emergencyFlag = !emergencyFlag;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        if (balances[_from] >= _value && _allowance >= _value && _value > 0) {
            balances[_to] += _value;
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function mint(address _to, uint256 _amount) onlyOwner public returns (bool) {
        require(!emergencyFlag);

        totalSupply = totalSupply.add(_amount);

        require(totalSupply <= tokenCreationCap);

        balances[_to] += _amount;

        Mint(_to, _amount);

        return true;
    }
    function preSaleBlockNumber() external view returns (uint256) {
        return 4000000;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function changeEndBlock(uint256 newFinalBlockNumber) external onlyOwner returns (uint256){
        require(newFinalBlockNumber > fundingStartBlock);
        finalBlockNumber = newFinalBlockNumber;
    }
    function drain () external onlyOwner {
        ethFundDeposit.transfer(this.balance);
    }
    function buyToken() external payable {
        purchaseTokens();
    }
    function purchaseTokens() internal {
        require(!emergencyFlag);

        require(block.number <= fundingEndBlock);

        require(msg.value >= minTokenPurchaseAmount);

        uint256 tokensToMint = getTokenAmount(msg.value.mul(tokenPreSaleRate));

        totalSupply = totalSupply.add(tokensToMint);

        require(totalSupply <= tokenCreationPreSaleCap);

        balances[msg.sender] += tokensToMint;

        Mint(msg.sender, tokensToMint);
    }
    function getTokenAmount(uint256 weiAmount) internal view returns(uint256) {
        if ((block.number < fundingStartBlock) && (totalSupply < tokenCreationPreSaleCap)) {
            return(900);
        } else {
            return(700);
        }
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        if (balances[msg.sender] >= _value && _value > 0) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) onlyOwner public {
      if (newOwner != address(0)) {
        owner = newOwner;
      }
    }
}

