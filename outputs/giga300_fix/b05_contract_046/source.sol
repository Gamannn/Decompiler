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

contract TokenSale {
    using SafeMath for uint256;
    address public creator;
    ERC20 public tokenContract;
    uint256 public tokenPrice;
    uint256 public deadline;
    event TokenPurchase(address indexed purchaser, uint256 value, uint256 amount);
    modifier onlyCreator() {
      require(msg.sender == creator);
      _;
    }
}

contract ERC20 {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function transfer(address _to, uint256 _value) public returns (bool);
    function balanceOf(address _owner) public view returns (uint256 balance);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool);
    function approve(address _spender, uint256 _value) public returns (bool);
    function allowance(address _owner, address _spender) public view returns (uint256 remaining);
    function payout() external {
        creator.transfer(this.balance);
    }
    function setPrice(uint256 newTokenPrice) public onlyCreator {
        tokenPrice = newTokenPrice;
    }
    function buyTokens(address beneficiary) public payable {
        require(now < deadline && tokenPrice > 0);

        uint256 tokens = msg.value.mul(10**18).div(tokenPrice);
        tokenContract.transfer(beneficiary, tokens);
    }
    function setDeadline(uint256 newDeadline) public onlyCreator {
        deadline = newDeadline;
    }
}

