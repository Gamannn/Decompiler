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
    uint256 public constant decimals = 18;
    uint256 public constant tokenPreSaleRate = 560;
    uint256 public constant tokenCrowdsaleRate = 450;
    uint256 public constant tokenCreationPreSaleCap = 100000000000000000000000000;
    uint256 public constant tokenCreationCap = 400000000000000000000000000;
    uint256 public fundingStartBlock;
    uint256 public fundingEndBlock;
    uint256 public constant preSaleBlockNumber = 100000;
    uint256 public constant minTokenPurchaseAmount = 100000000000000000;
    address public constant ethFundDeposit = 0xee9B66740ECF1A3E583E61B66C5B8563882B5D12;
    bool public emergencyFlag = false;
    string public constant version = '1.0';
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function () external payable {
    	this.buyToken();
    }
    function emergencyToggle() external onlyOwner {
        emergencyFlag = !emergencyFlag;
    }
    function approve(address _spender, uint256 _amount) public returns (bool success) {
        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {

        if (balances[_from] >= _amount && allowed[_from][msg.sender] >= _amount && _amount > 0) {
            balances[_to] += _amount;
            balances[_from] -= _amount;
            allowed[_from][msg.sender] -= _amount;
            Transfer(_from, _to, _amount);
            return true;
        } else {
            return false;
        }
    }
    function mint(address _beneficiary, uint256 _amount) public onlyOwner returns (bool success) {
        require(!emergencyFlag);

        totalSupply = totalSupply.add(_amount);

        require(totalSupply <= tokenCreationCap);

        balances[_beneficiary] += _amount;

        Transfer(this, _beneficiary, _amount);

        return true;
    }
    function finalBlockNumber() public view returns (uint256) {
        return fundingEndBlock;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function changeEndBlock(uint256 newEndBlock) external onlyOwner returns (uint256){
        require(newEndBlock > fundingStartBlock);
        fundingEndBlock = newEndBlock;
    }
    function drain() external onlyOwner {
        ethFundDeposit.transfer(this.balance);
    }
    function buyToken() external payable {
        purchaseTokens(msg.value);
    }
    function purchaseTokens(uint256 _invest) internal {
        require(emergencyFlag == false);

        require(block.number <= fundingEndBlock);

        require(_invest >= minTokenPurchaseAmount);

        uint256 tokens = getTokenAmount(_invest);

        totalSupply = totalSupply.add(tokens);

        require(totalSupply <= tokenCreationCap);

        balances[msg.sender] += tokens;

        Transfer(this, msg.sender, tokens);
    }
    function getTokenAmount(uint256 _invest) internal view returns (uint256) {
        if (block.number < preSaleBlockNumber && totalSupply < tokenCreationPreSaleCap){
            return (_invest.mul(tokenPreSaleRate)).div(1 ether);
        } else {
            return (_invest.mul(tokenCrowdsaleRate)).div(1 ether);
        }
    }
    function transfer(address _to, uint256 _amount) public returns (bool success) {
        if (balances[msg.sender] >= _amount && _amount > 0) {
            balances[msg.sender] -= _amount;
            balances[_to] += _amount;
            Transfer(msg.sender, _to, _amount);
            return true;
        } else {
            return false;
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
      if (newOwner != address(0)) {
        owner = newOwner;
      }
    }
}
