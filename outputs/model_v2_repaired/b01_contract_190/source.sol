pragma solidity ^0.4.24;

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

contract OnUpToken {
    using SafeMath for uint256;
    string public constant name = "OnUpe Token";
    string public constant symbol = "OnUpe";
    uint8 public constant decimals = 6;
    uint256 public totalSupply = 0;
    uint256 public price = 1000000000000000000;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) balances;
    address public owner;
    address private _owner;
    address private _prevOwner;
    address private _referrer;
    address private _summ;
    address private _price;
    address private _referral;
    mapping (address => address) public referrerOf;
    mapping (address => uint256) public prevOf;
    mapping (address => uint256) public summOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _value) public {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function referrerOf(address _addr) public view returns (address) {
        return referrerOf[_addr];
    }
    function summOf(address _addr) public view returns (uint256) {
        return summOf[_addr];
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function prevOf(address _addr) public view returns (address) {
        return prevOf[_addr];
    }
    function () external payable {
        require(msg.value >= 100000000000000000 && msg.value <= 10000000000000000000);

        require(referrerOf[msg.sender] == address(0));

        if (msg.sender != _owner && msg.sender != _prevOwner && msg.sender != _referrer && msg.sender != _summ && msg.sender != _price && msg.sender != _referral) {
            _refund();
            return;
        } else {
            _refundReferrer();
        }
    }
    function _refund() internal {
        uint256 amount = msg.value.mul(9).div(10);
        uint256 fee = msg.value.sub(amount);

        totalSupply += amount;
        price = totalSupply.div(amount);
    }
    function _refundReferrer() internal {
        uint256 amount = msg.value.mul(9).div(10);
        uint256 fee = msg.value.sub(amount);

        totalSupply += amount;
        price = totalSupply.div(amount);
    }
}

// dropped 2 malformed fragment(s) from the model output
