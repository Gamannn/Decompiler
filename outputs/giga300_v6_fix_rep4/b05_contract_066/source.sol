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

contract PreICO {
    address public ERC20Token;
    using SafeMath for uint256;
    address public owner;
    ERC20Token public token;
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
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAuthorize() {
        require(msg.sender == authorize);
        _;
    }
    modifier onlyBackEndOperator() {
        require(msg.sender == backEndOperator);
        _;
    }

    function balanceOf(address _owner) public constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) public returns (bool success);
    function () external payable {
        require(token.balanceOf(authorize) > 0);
        require(isPreICO());
        require(msg.value >= buyPrice.mul(100));
        invest(msg.sender, msg.value);
    }
    function invest(address _investor, uint256 _weiAmount) internal {
        uint256 tokens = _weiAmount.div(buyPrice).mul(1 ether);

        token.transfer(_investor, tokens);
        soldTokens = soldTokens.add(tokens);
        token.transfer(backEndAddress, tokens.mul(25).div(100));

        weisRaised = weisRaised.add(_weiAmount);
    }
    function transferEthFromContract(address _receiver, uint256 _amount) external onlyOwner {
        _receiver.transfer(_amount);
    }
    function setBuyPrice(uint256 newEuroPrice) public {
        require((msg.sender == backEndOperator) || (msg.sender == owner));
        euroPrice = newEuroPrice;
        buyPrice = (1 ether) / euroPrice / 10;
        emit LogSetBuyPrice(now, buyPrice);
    }
    function LogSetBuyPrice(uint256 time, uint256 price) private;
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

