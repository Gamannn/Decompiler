pragma solidity ^0.4.25;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

interface ERC20 {
    function transfer (address _beneficiary, uint256 _tokenAmount) external returns (bool);
    function mintFromICO(address _to, uint256 _amount) external  returns(bool);
    function isWhitelisted(address wlCandidate) external returns(bool);
}

contract PreICO {
    using SafeMath for uint;
    address public owner;
    ERC20 public token;
    ERC20 public authorize;
    address public backEndOperator = msg.sender;
    address bounty = 0x0cdb839B52404d49417C8Ded6c3E2157A06CdD37;
    mapping(address=>bool) public whitelist;
    mapping(address => uint256) public investedEther;
    uint256 public startPreICO = 1543700145;
    uint256 public endPreICO = 1547510400;
    uint256 public investors;
    uint256 public weisRaised;
    uint256 public hardCap1Stage = 10000000*1e18;
    uint256 public buyPrice;
    uint256 public euroPrice;
    uint256 public soldTokens;
    event Authorized(address wlCandidate, uint timestamp);
    event Revoked(address wlCandidate, uint timestamp);
    event UpdateDollar(uint256 time, uint256 _rate);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier backEnd() {
        require(msg.sender == backEndOperator || msg.sender == owner);
        _;
    }

    function () public payable {
        require(authorize.isWhitelisted(msg.sender));
        require(isPreICO());
        require(msg.value >= buyPrice.mul(100));
        SalePreICO(msg.sender, msg.value);
        require(soldTokens<=hardCap1Stage);
        investedEther[msg.sender] = investedEther[msg.sender].add(msg.value);
    }
    function SalePreICO(address _investor, uint256 _value) internal {
        uint256 tokens = _value.mul(1e18).div(buyPrice);
        token.mintFromICO(_investor, tokens);
        soldTokens = soldTokens.add(tokens);

        uint256 tokensBoynty = tokens.div(250);
        token.mintFromICO(bounty, tokensBoynty);

        weisRaised = weisRaised.add(_value);
    }
    function transferEthFromContract(address _to, uint256 amount) public onlyOwner {
        _to.transfer(amount);
    }
    function setBuyPrice(uint256 _dollar) public backEnd {
        euroPrice = _dollar;
        buyPrice = (1e18/euroPrice).div(10);
        emit UpdateDollar(now, euroPrice);
    }
    function isPreICO() public constant returns(bool) {
        return now >= startPreICO && now <= endPreICO;
    }
    function setBackEndAddress(address newBackEndOperator) public onlyOwner {
        backEndOperator = newBackEndOperator;
    }
    function setStartSale(uint256 newStartSale) public onlyOwner {
        startPreICO = newStartSale;
    }
    function setEndSale(uint256 newEndSale) public onlyOwner {
        endPreICO = newEndSale;
    }
}

