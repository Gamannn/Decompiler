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

contract Sale {
    using SafeMath for uint256;
    address public owner;
    ERC20 public token;
    address public wallet;
    uint256 public currentRate;
    uint256 public remainTokens;
    uint256 public constant limitTokenForSale = 1000000000000000000000000000;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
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
    event ChangeRate(uint256 rate);

    function balanceOf(address _owner) public view returns (uint256 balance);
    function transfer(address _to, uint256 _value) public returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function approve(address _spender, uint256 _value) public returns (bool success);
    function allowance(address _owner, address _spender) public view returns (uint256 remaining);
    function changeRate(uint256 _rate) external onlyOwner {
        require(_rate > 0);
        currentRate = _rate;
        ChangeRate(_rate);
    }
    function finish() external onlyOwner {
        uint256 tokens = remainTokens();
        token.transfer(wallet, tokens);
        Transfer(this, wallet, tokens);
    }
    function getEther(uint256 _amount) external payable onlyOwner {
        require(_amount <= this.balance);

        wallet.transfer(_amount);
        Transfer(this, _amount);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        owner = newOwner;
        OwnershipTransferred(owner, newOwner);
    }
    function () external payable {
        require(msg.value > 0);
        uint256 tokens = msg.value.mul(currentRate);

        require(tokens <= remainTokens);
        token.transfer(msg.sender, tokens);
    }
}

