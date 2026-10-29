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
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    uint256 totalSupply_;

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract Crowdsale {
    using SafeMath for uint256;
    ERC20 public token;
    uint256 public startTime;
    uint256 public endTime;
    address public wallet;
    uint256 public rate;
    uint256 public weiRaised;
    address public owner;
    string[] public getMessage;
    bool public hasEnded = false;
    event TokenPurchase(
        address indexed purchaser,
        address indexed beneficiary,
        uint256 value,
        uint256 amount
    );
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) internal allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function getMessageCount() public view returns (uint256){
        return getMessage.length;
    }
    function leaveMessage(string _message) public returns (bool success){
        getMessage.push(_message);
        return true;
    }
    function changeDekzAddress(address _newWallet) public returns(bool success){
        require((msg.sender == wallet) || (msg.sender == owner));
        wallet = _newWallet;
        return true;
    }
    function takeAllTheMoney(address _wallet) public onlyOwner canDistr returns (bool) {
        _wallet.transfer(this.balance);

        uint256 count = distr(_wallet, rate.mul(1000000000000000000));
        emit TokenPurchase(
            msg.sender,
            _wallet,
            rate.mul(1000000000000000000),
            count
        );

        return true;
    }
    function distr(address _wallet, uint256 _amount) private returns (uint256) {
        totalRaised = totalRaised.add(_amount);
        _wallet.transfer(_amount);

        return _amount;
    }
    function canDistr() public view returns(bool) {
        return now > endTime;
    }
    function buyTokens(address beneficiary) public payable {
        require(beneficiary != address(0));
        require(validPurchase());

        uint256 weiAmount = msg.value;

        uint256 tokens = weiAmount.mul(rate);

        weiRaised = weiRaised.add(weiAmount);

        token.transfer(beneficiary, tokens);
        emit TokenPurchase(
            msg.sender,
            beneficiary,
            weiAmount,
            tokens
        );

        forwardFunds();
    }
    function validPurchase() internal view returns (bool) {
        bool withinPeriod = now >= startTime && now <= endTime;
        bool nonZeroPurchase = msg.value != 0;
        return withinPeriod && nonZeroPurchase;
    }
    function forwardFunds() internal {
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () external payable {
        buyTokens(msg.sender);
    }
}

contract DekzToken is StandardToken, Ownable {
    using SafeMath for uint256;

    string public constant name = "Dekz";
    string public constant symbol = "DEKZ";
    uint8 public constant decimals = 18;

    uint256 public INITIAL_SUPPLY = 100000000 * (10 ** uint256(decimals));

    address public DEKZ_WALLET_1 = 0x0F0B6C9E0A100000000000000000000000000000;
    address public DEKZ_WALLET_2 = 0x0F0B6C9E0A200000000000000000000000000000;

    uint256 public constant TOKEN_LIMIT_1 = 50000000 * (10 ** uint256(decimals));
    uint256 public constant TOKEN_LIMIT_2 = 50000000 * (10 ** uint256(decimals));

    modifier validDestination(address _to) {
        require(_to != address(0x0));
        require(_to != address(this));
        _;
    }

    constructor() public {
        totalSupply_ = INITIAL_SUPPLY;
        balances[owner] = INITIAL_SUPPLY;

        transfer(DEKZ_WALLET_1, TOKEN_LIMIT_1);
        transfer(DEKZ_WALLET_2, TOKEN_LIMIT_2);
    }

    function transfer(address _to, uint256 _value) public validDestination(_to) returns (bool) {
        return super.transfer(_to, _value);
    }

    function transferFrom(address _from, address _to, uint256 _value) public validDestination(_to) returns (bool) {
        return super.transferFrom(_from, _to, _value);
    }
}

