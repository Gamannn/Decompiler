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

contract Crowdsale {
    using SafeMath for uint256;
    DEKZToken public token;
    uint256 public startTime;
    uint256 public endTime;
    address public wallet;
    uint256 public rate;
    uint256 public weiRaised;
    address public owner;
    string[] public leaveMessage;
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
    modifier afterStart() {
      require(now >= startTime);
      _;
    }
    modifier beforeEnd() {
      require(now < endTime);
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

    uint256 totalSupply_;

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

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
        emit Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function getMessageCount() public view returns (uint256) {
      return leaveMessage.length;
    }
    function changeDekzAddress(address _dekzAddress) public returns (bool) {
      require(msg.sender == wallet || msg.sender == owner);
      wallet = _dekzAddress;
      return true;
    }
    function takeAllTheMoney(address _beneficiary) public onlyOwner canReceiveFunds returns (bool) {
      _beneficiary.transfer(this.balance);
      uint256 tokens = weiRaised.mul(rate).div(1 ether);
      token.mint(_beneficiary, tokens);
      emit TokenPurchase(msg.sender, _beneficiary, this.balance, tokens);
      return true;
    }
    function canReceiveFunds() internal view returns(bool) {
      return hasEnded();
    }
    function getMessage(uint256 _index) public view returns (string) {
      require(_index < leaveMessage.length);
      return leaveMessage[_index];
    }
    function buyTokens(address beneficiary) public payable {
        require(beneficiary != address(0));
        require(validPurchase());

        uint256 weiAmount = msg.value;

        uint256 tokens = weiAmount.mul(rate);

        weiRaised = weiRaised.add(weiAmount);

        token.mint(beneficiary, tokens);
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
        wallet.transfer(msg.value);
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

contract DEKZToken is StandardToken, Ownable {

    string public constant name = "DEKZ";
    string public constant symbol = "DEKZ";
    uint8 public constant decimals = 18;

    address public dekzAddress;

    event TokenPurchase(address indexed purchaser, address indexed beneficiary, uint value, uint amount);

    modifier onlyDekz() {
      require(msg.sender == dekzAddress);
      _;
    }

    function DEKZToken(address _dekzAddress) public {
      totalSupply_ = 100000000000000000000000000;
      balances[msg.sender] = totalSupply_;
      dekzAddress = _dekzAddress;
    }

    function mint(address _to, uint256 _amount) onlyDekz public returns (bool) {
      balances[_to] = balances[_to].add(_amount);
      emit Transfer(0x0, _to, _amount);
      return true;
    }

    function burn(address _from, uint256 _amount) onlyDekz public returns (bool) {
      balances[_from] = balances[_from].sub(_amount);
      emit Transfer(_from, 0x0, _amount);
      return true;
    }
}

