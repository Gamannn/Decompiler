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

contract FIDEToken {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    string public constant name = "FIDERATE";
    string public constant symbol = "LIPS";
    uint8 public constant decimals = 0;
    address public ethFundDeposit;
    address public tokenFundDeposit;
    bool public isFinalized = false;
    uint256 public fundingStartBlock;
    uint256 public fundingEndBlock;
    uint256 public crowdsaleSupply;
    uint256 public tokenExchangeRate = 1000000000000000000;
    uint256 public constant tokenCreationCap = 1000000000000000000000000000;
    uint256 public tokenCrowdsaleCap = 1000000000000000000000000000;
    string public constant version = '1';
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyPayloadSize(uint numwords) {
       require(msg.data.length == numwords * 32 + 4);
       _;
    }

    function () payable external {
        require(!isFinalized);

        require(block.number >= fundingStartBlock);
        require(block.number < fundingEndBlock);

        require(msg.value > 0);

        uint256 tokensToMint = msg.value.mul(tokenExchangeRate);

        crowdsaleSupply = crowdsaleSupply.add(tokensToMint);
        require(crowdsaleSupply < tokenCrowdsaleCap);

        balanceOf[msg.sender] = balanceOf[msg.sender].add(tokensToMint);
        balanceOf[tokenFundDeposit] = balanceOf[tokenFundDeposit].sub(tokensToMint);

        emit Transfer(msg.sender, this, tokensToMint);
    }
    function finalize(uint256 amount) external {
        require(!isFinalized);

        isFinalized = true;

        require(amount < this.balance);

        ethFundDeposit.transfer(amount);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        if (_value > balanceOf[_from] || _value > allowance[_from][msg.sender] || _value <= 0) {
            return false;
        } else {
            balanceOf[_to] += _value;
            balanceOf[_from] -= _value;
            allowance[_from][msg.sender] -= _value;
            emit Transfer(_from, _to, _value);
            return true;
        }
    }
    function checkContractBalance() external view returns (uint256) {
        return this.balance;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        if (balanceOf[msg.sender] >= _value && _value > 0) {
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            emit Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function updateParams(
        uint256 _crowdsaleSupply,
        uint256 _tokenExchangeRate,
        uint256 _fundingStartBlock,
        uint256 _fundingEndBlock
    ) external {
        require(block.number < fundingStartBlock);
        require(!isFinalized);

        crowdsaleSupply = _crowdsaleSupply;
        tokenExchangeRate = _tokenExchangeRate;
        fundingStartBlock = _fundingStartBlock;
        fundingEndBlock = _fundingEndBlock;
    }
    function createTokens() payable external {
        require(!isFinalized);

        require(block.number >= fundingStartBlock);
        require(block.number < fundingEndBlock);

        require(msg.value > 0);

        uint256 tokensToMint = msg.value.mul(tokenExchangeRate);

        crowdsaleSupply = crowdsaleSupply.add(tokensToMint);
        require(crowdsaleSupply < tokenCrowdsaleCap);

        balanceOf[msg.sender] = balanceOf[msg.sender].add(tokensToMint);
        balanceOf[tokenFundDeposit] = balanceOf[tokenFundDeposit].sub(tokensToMint);

        emit Transfer(this, msg.sender, tokensToMint);
    }
}

