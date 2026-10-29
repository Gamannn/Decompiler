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

interface ERC20Interface {
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

contract TokenERC20 is ERC20Interface {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    function transfer(address _to, uint256 _value) public returns (bool success);
    function approve(address _spender, uint256 _value) public returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
}

contract Crowdsale {
    using SafeMath for uint256;
    address public tokenReward;
    uint256 public price;
    address public creator;
    address public owner;
    uint256 public startDate;
    uint256 public endDate;
    mapping(address => bool) public tokenAddress;
    mapping(address => uint256) public balanceOfEther;
    mapping(address => uint256) public balanceOf;
    event FundTransfer(address backer, uint etherAmount, bool isContribution);
    modifier onlyCreator() {
        require(msg.sender == creator);
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function setOwner(address newOwner) public onlyCreator {
        owner = newOwner;
    }
    function setToken(address newToken) public onlyCreator {
        tokenReward = newToken;
    }
    function sendToken(address receiver, uint amount) public onlyCreator {
        TokenERC20(tokenReward).transfer(receiver, amount);
    }
    function setEndtDate(uint256 newEndDate) public onlyCreator {
        endDate = newEndDate;
    }
    function setStartDate(uint256 newStartDate) public onlyCreator {
        startDate = newStartDate;
    }
    function setPrice(uint256 newPrice) public onlyCreator {
        price = newPrice;
    }
    function () payable public {
        require(now > startDate);
        require(now < endDate);
        uint amount = msg.value.div(10**18).mul(price);
        balanceOfEther[msg.sender] += amount;
        TokenERC20(tokenReward).transfer(msg.sender, amount);
        emit FundTransfer(msg.sender, msg.value, true);
        owner.transfer(msg.value);
    }
}

