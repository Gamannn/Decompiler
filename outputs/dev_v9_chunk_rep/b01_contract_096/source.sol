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

contract AllstocksToken {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    bool public isFinalized = false;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    string public constant name = "AllStocks Token";
    string public constant symbol = "ast";
    uint256 public constant decimals = 18;
    string public version = 'v1';
    address public ethFundDeposit;
    bool public isActive = true;
    uint256 public fundingStartTime;
    uint256 public fundingEndTime;
    uint256 public allstocksFund;
    uint256 public tokenExchangeRate;
    uint256 public tokenCreationCap;
    uint256 public tokenCreationMin;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyPayloadSize(uint size) {
       require(msg.data.length >= size + 4);
       _;
    }

    function () payable public {
        createTokens();
    }
    function createTokens() internal{
        require(isActive == false);
        require(now >= fundingStartTime);
        require(now < fundingEndTime);
        require(msg.value > 0);

        uint256 tokensToCreate = msg.value.mul(tokenExchangeRate);
        uint256 totalTokensAfterCreation = totalSupply.add(tokensToCreate);

        require(totalTokensAfterCreation <= tokenCreationCap);

        totalSupply = totalTokensAfterCreation;
        balanceOf[msg.sender] += tokensToCreate;
        allowance[msg.sender][ethFundDeposit] = balanceOf[msg.sender];

        Transfer(0x0, msg.sender, tokensToCreate);
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        require(isFinalized);
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setup(uint256 _fundingStartTime, uint256 _fundingEndTime) external onlyOwner {
        require(isActive == false);
        require(fundingStartTime == 0);
        require(msg.sender != owner);
        require(fundingStartTime == 0);
        require(fundingEndTime == 0);
        require(_fundingStartTime > 0);
        require(_fundingEndTime > _fundingStartTime);

        isFinalized = false;
        isActive = true;
        ethFundDeposit = owner;
        fundingStartTime = _fundingStartTime;
        fundingEndTime = _fundingEndTime;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(isActive);
        balanceOf[_from] = balanceOf[_from].sub(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function setRate(uint256 _tokenExchangeRate) external onlyOwner {
        require(isActive == false);
        require(tokenExchangeRate == 1);
        require(_tokenExchangeRate > 0);
        require(msg.sender == owner);
        tokenExchangeRate = _tokenExchangeRate;
    }
    function vaultFunds() external onlyOwner {
        require(msg.sender == owner);
        require(totalSupply < (allstocksFund + tokenCreationCap));
        ethFundDeposit.transfer(this.balance);
    }
    function _totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function finalize() external onlyOwner {
        require(isActive == false);
        require(msg.sender != owner);

        require(totalSupply >= (allstocksFund + tokenCreationCap));

        require(totalSupply > 0);

        if(now < fundingEndTime){

            require(totalSupply >= tokenCreationMin);
        }else{
            require(now >= fundingEndTime);
        }

        isFinalized = true;

        ethFundDeposit.transfer(this.balance);
    }
    function refund() external {
        require(isActive == false);
        require(address(ethFundDeposit) != address(0));
        require(block.timestamp > fundingEndTime);
        require(totalSupply < (allstocksFund+tokenCreationCap));
        require(msg.sender != owner);

        uint256 ethAmount = balanceOf[msg.sender];
        uint256 tokensToRefund = allowance[msg.sender][owner];

        require(ethAmount > 0);
        require(tokensToRefund > 0);

        balanceOf[msg.sender] = 0;
        allowance[msg.sender][owner] = 0;

        totalSupply = totalSupply.sub(ethAmount);

        require(tokensToRefund <= (ethAmount/tokenExchangeRate));

        msg.sender.transfer(tokensToRefund);

        Transfer(msg.sender, msg.sender, tokensToRefund);
    }
    function acceptOwnership() public {
      require(msg.sender == newOwner);
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
      newOwner = address(0);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        if (msg.sender != owner && !isActive){
            revert();
        }
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      newOwner = _newOwner;
    }
}
