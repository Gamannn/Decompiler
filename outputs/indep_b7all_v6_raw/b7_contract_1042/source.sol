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

contract owned {
    address public owner;
    constructor () public {
        owner = msg.sender;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
}

contract Crowdsale {
    using SafeMath for uint256;
    Token public tokenReward;
    uint256 public price;
    address public creator;
    address public owner;
    uint256 public startDate;
    uint256 public endDate;
    mapping(address => bool) public tokenAddress;
    mapping(address => uint256) public balanceOfEther;
    mapping(address => uint256) public balanceOf;
    event GoalReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
}

contract Token is owned {
    using SafeMath for uint256;
    string public standard = 'Token 0.1';
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);

    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(balanceOf[msg.sender] >= _value);
        require(balanceOf[_to].add(_value) > balanceOf[_to]);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(_spender != address(0));

        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(balanceOf[_from] >= _value);
        require(balanceOf[_to].add(_value) > balanceOf[_to]);
        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function setOwner(address _owner) public {
        require(msg.sender == creator);
        owner = _owner;
    }
    function setToken(address _token) public {
        require(msg.sender == creator);
        tokenReward = Token(_token);
    }
    function sendToken(address target, uint256 mintedAmount) public onlyOwner {
        tokenReward.transfer(target, mintedAmount);
    }
    function setEndtDate(uint256 _endDate) public {
        require(msg.sender == creator);
        endDate = _endDate;
    }
    function setStartDate(uint256 _startDate) public {
        require(msg.sender == creator);
        startDate = _startDate;
    }
    function setPrice(uint256 _price) public {
        require(msg.sender == creator);
        price = _price;
    }
    function () payable public {
        require(now > startDate);
        require(now < endDate);

        uint256 amount = msg.value.div(1 ether).mul(price);
        balanceOfEther[msg.sender] += amount;

        tokenReward.transfer(msg.sender, price);
        emit FundTransfer(msg.sender, price, true);

        owner.transfer(msg.value);
    }
}

