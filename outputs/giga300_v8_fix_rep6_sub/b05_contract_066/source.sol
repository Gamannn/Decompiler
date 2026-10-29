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

contract ERC20TokenInterface {
    function totalSupply() public constant returns (uint256 supply);

    function balanceOf(address _owner) public constant returns (uint256 balance);

    function transfer(address _to, uint256 _value) public returns (bool success);

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);

    function approve(address _spender, uint256 _value) public returns (bool success);

    function allowance(address _owner, address _spender) public constant returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
}

contract PreICO {
    using SafeMath for uint256;
    address public owner;
    ERC20TokenInterface public token;
    address public authorize;
    address public backEndOperator;
    address private backEndAddress;
    mapping (address => bool) public whitelist;
    mapping (address => uint256) public investedEther;
    uint256 public startPreICO;
    uint256 public endPreICO;
    uint256 public investors;
    uint256 public weisRaised;
    uint256 public hardCap1Stage;
    uint256 public buyPrice;
    uint256 public euroPrice;
    uint256 public soldTokens;
    bool public isPreICO = true;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAuthorize {
        require(msg.sender == authorize);
        _;
    }
    modifier onlyBackEndOperator {
        require(msg.sender == backEndOperator);
        _;
    }

    function () payable public {
        require(token.totalSupply() > 0);
        require(isPreICO); // Removed parentheses
        require(msg.value >= hardCap1Stage.div(100));
        makePurchase();
    }
    function makePurchase() internal {
        uint256 tokensAmount = msg.value.mul(1 ether).div(buyPrice);
        token.transfer(msg.sender, tokensAmount);
        soldTokens = soldTokens.add(tokensAmount);
        token.transfer(backEndAddress, tokensAmount.mul(euroPrice).div(100));
        weisRaised = weisRaised.add(msg.value);
        investedEther[msg.sender] = investedEther[msg.sender].add(msg.value);
        require(soldTokens <= hardCap1Stage);
        investedEther[msg.sender] = investedEther[msg.sender].add(msg.value);
    }
    function transferEthFromContract(address _investor, uint256 _amount) public onlyOwner {
        _investor.transfer(_amount);
    }
    function setBuyPrice(uint256 _buyPrice) public {
        require((msg.sender == backEndOperator) || (msg.sender == owner));
        buyPrice = _buyPrice;
        euroPrice = 1 ether / buyPrice;
        euroPrice = euroPrice / 10;
        LogSetEuroRate(now, euroPrice);
    }
    function LogSetEuroRate(uint256 _time, uint256 _euroPrice) private {
        euroPrice = _euroPrice;
    }
    function setBackEndAddress(address _backEndAddress) public onlyOwner {
        backEndAddress = _backEndAddress;
    }
    function setStartSale(uint256 _startPreICO) public onlyOwner {
        startPreICO = _startPreICO;
    }
    function setEndSale(uint256 _endPreICO) public onlyOwner {
        endPreICO = _endPreICO;
    }
}