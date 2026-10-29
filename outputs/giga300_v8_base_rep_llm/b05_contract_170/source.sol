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
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address public owner;
    string public constant name = "GLXCoin";
    string public constant symbol = "GLXC";
    uint8 public constant decimals = 18;
    bool public emergencyFlag = false;
    uint256 public constant tokenCreationPreSaleCap = 100000000000000000000000000;
    uint256 public constant tokenCreationCap = 200000000000000000000000000;
    uint256 public fundingStartBlock = 1000000;
    uint256 public fundingEndBlock = 1000000;
    uint256 public finalBlockNumber = 1000000;
    uint256 public constant tokenPreSaleRate = 900;
    uint256 public constant tokenCrowdsaleRate = 700;
    uint256 public constant minTokenPurchaseAmount = 1 finney;
    address public constant ethFundDeposit = 0xee9B66740ECF1A3E583E61b66C5B8563882B5D12;
    string public version = 'v1';
    uint256 public constant preSaleBlockNumber = 100000;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        buyToken();
    }
    function emergencyToggle() external onlyOwner {
        emergencyFlag = !emergencyFlag;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        if (balanceOf[_from] >= _value && allowance[_from][msg.sender] >= _value && _value > 0) {
            balanceOf[_to] += _value;
            balanceOf[_from] -= _value;
            allowance[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function mint(address target, uint256 mintedAmount) onlyOwner public returns (bool success) {
    	require(!emergencyFlag);
    	totalSupply = totalSupply.add(mintedAmount);
    	require(totalSupply <= tokenCreationCap);

    	balanceOf[target] += mintedAmount;
    	Transfer(0, this, mintedAmount);
    	return true;
    }
    function changeEndBlock(uint256 newFinalBlockNumber) onlyOwner public returns (uint256){
        require(newFinalBlockNumber > fundingEndBlock);
        fundingEndBlock = newFinalBlockNumber;
        return fundingEndBlock;
    }
    function drain() external onlyOwner {
        ethFundDeposit.transfer(this.balance);
    }
    function buyToken() payable external {
        doBuyTokens();
    }
    function doBuyTokens() internal {
        require(!emergencyFlag);

        require(block.number <= fundingEndBlock);

        require(msg.value >= minTokenPurchaseAmount);

        uint256 tokensToMint = getTokenCountForEth(msg.value.mul(tokenCrowdsaleRate));

        totalSupply = totalSupply.add(tokensToMint);

        require(totalSupply <= tokenCreationCap);

        balanceOf[msg.sender] += tokensToMint;

        Transfer(this, msg.sender, tokensToMint);
    }
    function getTokenCountForEth(uint256 ethValue) internal view returns (uint256) {
        if ((block.number < preSaleBlockNumber) && (totalSupply < tokenCreationPreSaleCap)) {
            return ethValue.mul(tokenPreSaleRate);
        } else {
            return ethValue.mul(tokenCrowdsaleRate);
        }
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        if (balanceOf[msg.sender] >= _value && _value > 0) {
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function transferOwnership(address newOwner) onlyOwner public {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

