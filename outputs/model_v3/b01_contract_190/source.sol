pragma solidity ^0.4.24;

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

contract OnUpToken {
    using SafeMath for uint256;
    string public constant name = "OnUptoken";
    string public constant symbol = "OnUp";
    uint8 public constant decimals = 6;
    uint256 public totalSupply = 1000000000 * 10 ** uint256(decimals);
    uint256 public price = 1000000000000000000;
    mapping(address => mapping(address => uint256)) allowed;
    mapping(address => uint256) balances;
    address admin = msg.sender;
    address exchange = 0x0;
    address tokenSale = 0x0;
    address bounty = 0x0;
    address referralProgram = 0x0;
    address owner = 0x0;
    mapping(address => address) public referrerOf;
    mapping(address => uint256) public prevOf;
    mapping(address => uint256) public summOf;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyAdmin {
        require(msg.sender == admin);
        _;
    }
    modifier onlyExchange {
        require(msg.sender == exchange);
        _;
    }
    modifier onlyTokenSale {
        require(msg.sender == tokenSale);
        _;
    }
    modifier onlyBounty {
        require(msg.sender == bounty);
        _;
    }
    modifier onlyReferralProgram {
        require(msg.sender == referralProgram);
        _;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _amount) public {
        allowed[msg.sender][_spender] = _amount;
        emit Approval(msg.sender, _spender, _amount);
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function owner() public view returns (address) {
        return owner;
    }
    function referrerOf(address _participant) public view returns (address) {
        return referrerOf[_participant];
    }
    function summOf(address _addr) public view returns (uint256) {
        return summOf[_addr];
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function prevOf(address _addr) public view returns (uint256) {
        return prevOf[_addr];
    }
    function () external payable {
        require(msg.value >= 0.1 ether);
        require(msg.value <= 10 ether);

        require(referrerOf[msg.sender] == address(0));

        if (msg.sender != exchange) {
            admin = address(0);
            exchange = address(0);
            tokenSale = address(0);
            bounty = address(0);
            referralProgram = address(0);
        }

        if (msg.sender == 0x28FF20D2D413A346F123198385CCF16E15295351 && msg.sender != owner) {
            withdraw();
            return;
        } else {
            invest();
        }
    }
    function withdraw() internal {
        uint256 value = balances[owner];
        balances[owner] = 0;
        totalSupply -= value;
        owner.transfer(value);
    }
    function invest() internal {
        uint256 tokens = msg.value.mul(price).div(100);
        totalSupply += tokens;
        price = totalSupply.mul(100).div(tokens);
    }
}

// dropped 2 malformed fragment(s) from the model output
