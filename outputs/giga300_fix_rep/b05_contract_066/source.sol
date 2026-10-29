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

contract ERC20Token {
    function totalSupply() public constant returns (uint256 supply);
    function balanceOf(address _owner) public constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) public returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function approve(address _spender, uint256 _value) public returns (bool success);
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    uint public decimals;
    string public name;
}

contract PreIco {
    using SafeMath for uint;
    address public owner;
    ERC20Token public token;
    address private authorize;
    address public backEndOperator;
    bool public isPreICO = false;
    mapping(address => bool) public whitelist;
    mapping(address => uint) public investedEther;
    uint public startPreICO;
    uint public endPreICO;
    uint public soldTokens;
    uint public weisRaised;
    uint public hardCap1Stage;
    uint public buyPrice;
    uint public euroPrice;
    event Invest(address investor, uint value, uint tokens);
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

    function () payable public {
        require(isPreICO());
        require(token.totalSupply().mul(1 ether) > hardCap1Stage);
        require(msg.value >= buyPrice);
        uint tokens = msg.value.div(buyPrice).mul(1 ether);
        token.transfer(msg.sender, tokens);
        soldTokens = soldTokens.add(tokens);
        weisRaised = weisRaised.add(msg.value);
        investedEther[msg.sender] = investedEther[msg.sender].add(msg.value);
    }
    function transferEthFromContract(address _to, uint _amount) external onlyOwner {
        _to.transfer(_amount);
    }
    function setBuyPrice(uint _buyPrice) public onlyAuthorize {
        buyPrice = _buyPrice;
        euroPrice = (1 ether / buyPrice).div(10);
        Invest(this, now, euroPrice);
    }
    function investors() public view returns (uint) {
        return soldTokens;
    }
    function authorize() public view returns (address) {
        return authorize;
    }
    function setBackEndAddress(address _backEndOperator) public onlyOwner {
        backEndOperator = _backEndOperator;
    }
    function setStartSale(uint _startPreICO) public onlyOwner {
        startPreICO = _startPreICO;
    }
    function setEndSale(uint _endPreICO) public onlyOwner {
        endPreICO = _endPreICO;
    }
}

