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

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract Crowdsale {
    using SafeMath for uint256;
    address public owner;
    bool public halted;
    string public name;
    address public beneficiary;
    uint public startTime;
    uint public duration;
    uint public fundingGoal;
    uint public amountRaised;
    uint public price;
    Token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool public crowdsaleClosed;
    event GoalReached(uint amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier stopInEmergency {
        require (!halted);
        _;
    }
    modifier onlyInEmergency {
        require (halted);
        _;
    }
    modifier afterStart {
        require(now > startTime);
        _;
    }
    modifier beforeEnd {
        require(now < startTime.add(duration));
        _;
    }
    modifier afterEnd {
        require(now > startTime.add(duration));
        _;
    }
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    function transfer(address _to, uint256 _value) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract StandardToken is ERC20, BasicToken {

    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {

        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }

}

contract Token {
    using SafeMath for uint256;
    string public constant name = "CryptoPunk";
    string public constant symbol = "CP";
    uint8 public constant decimals = 0;
    uint256 public totalSupply = 10000;
    address ownerAddress;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner {
        require(msg.sender == ownerAddress);
        _;
    }

    function Token(address _ownerAddress) public {
        ownerAddress = _ownerAddress;
        balances[ownerAddress] = totalSupply;
    }
    function transfer(address _to, uint256 _value) public onlyOwner returns (bool) {
        return super.transfer(_to, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public onlyOwner returns (bool) {
        return super.transferFrom(_from, _to, _value);
    }
    function approve(address _spender, uint256 _value) public onlyOwner returns (bool) {
        return super.approve(_spender, _value);
    }
    function increaseApproval(address _spender, uint _addedValue) public onlyOwner returns (bool success) {
        return super.increaseApproval(_spender, _addedValue);
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public onlyOwner returns (bool success) {
        return super.decreaseApproval(_spender, _subtractedValue);
    }
    function finalizeSale () public onlyOwner {
        require(!crowdsaleClosed);
        crowdsaleClosed = true;
        GoalReached(amountRaised);
    }
    function halt() external onlyOwner {
        halted = true;
    }
    function balanceOf(address investor) public view returns (uint256) {
        return balanceOf[investor];
    }
    function withdrawal(uint _amount) public onlyOwner {
        beneficiary.transfer(_amount);
    }
    function unhalt() external onlyOwner onlyInEmergency {
        halted = false;
    }
    function changeBeneficiary(address _beneficiary) public onlyOwner {
        if (_beneficiary != address(0)) {
            beneficiary = _beneficiary;
        }
    }
    function transferOwnership(address newOwner) public onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}
