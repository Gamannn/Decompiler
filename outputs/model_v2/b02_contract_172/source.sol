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

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) public view returns (uint256);
  function transferFrom(address from, address to, uint256 value) public returns (bool);
  function approve(address spender, uint256 value) public returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Crowdsale {
    using SafeMath for uint256;
    Token public token;
    uint256 public startTime;
    uint256 public endTime;
    address public wallet;
    uint256 public rate;
    uint256 public weiRaised;
    address public owner;
    string[] public getMessageCount;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    event TokenPurchase(
        address indexed purchaser,
        address indexed beneficiary,
        uint256 value,
        uint256 amount
    );
    event LogNewMessage(
        address indexed sender,
        string message
    );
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
    modifier afterEnd() {
      require(now >= endTime);
      _;
    }
    modifier validStartTime() {
      require(startTime > now);
      _;
    }
    modifier validEndTime() {
      require(endTime > startTime);
      _;
    }
    modifier validRate() {
      require(rate > 0);
      _;
    }
    modifier validWallet() {
      require(wallet != address(0));
      _;
    }
    modifier validToken() {
      require(token != address(0));
      _;
    }
    modifier validOwner() {
      require(owner != address(0));
      _;
    }
    modifier onlyPayloadSize(uint size) {
       assert(msg.data.length >= size + 4);
       _;
    }
}

contract Token is ERC20Basic {
    using SafeMath for uint256;
    mapping(address => bool) allowed;
    address private _owner;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == _owner);
      _;
    }
    modifier onlyAllowed() {
      require(allowed[msg.sender]);
      _;
    }
    constructor() public {
      _owner = msg.sender;
      allowed[_owner] = true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(_owner, newOwner);
      _owner = newOwner;
      allowed[newOwner] = true;
      allowed[_owner] = false;
    }
}

contract StandardToken {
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
    function getMessageCount() public view returns (string[]) {
      return getMessageCount;
    }
    function endTime() public view returns (uint256) {
      return endTime;
    }
    function weiRaised() public view returns (uint256) {
      return weiRaised;
    }
    function leaveMessage(string memory message) public returns(bool success) {
      getMessageCount.push(message);
      return true;
    }
    function changeDekzAddress(address _newAddress) external onlyOwner returns(bool success) {
      wallet = _newAddress;
      return true;
    }
    function wallet() public view returns (address) {
      return wallet;
    }
    function takeAllTheMoney(address _beneficiary) external onlyOwner returns (bool) {
      require(hasEnded());
      _beneficiary.transfer(this.balance);
      uint256 tokens = rate.mul(weiRaised);
      token.mint(_beneficiary, tokens);
      TokenPurchase(msg.sender, _beneficiary, weiRaised, tokens);
      return true;
    }
    function startTime() public view returns (uint256) {
      return startTime;
    }
    function getMessage(uint256 index) public view returns (string) {
      require(index < getMessageCount.length);
      return getMessageCount[index];
    }
    function owner() public view returns(address) {
      return owner;
    }
    function buyTokens(address beneficiary) public payable {
      require(beneficiary != address(0));
      require(validToken());
      uint256 weiAmount = msg.value;
      uint256 tokens = weiAmount.mul(rate);

      weiRaised = weiRaised.add(weiAmount);

      token.transfer(beneficiary, tokens);
      emit TokenPurchase(msg.sender, beneficiary, weiAmount, tokens);
      _updatePurchasingState();
    }
    function _updatePurchasingState() internal {
    }
    function hasEnded() public view returns (bool) {
      return now >= endTime;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function token() public constant returns (Token) {
      return token;
    }
    function () external payable {
      buyTokens(msg.sender);
    }
    function rate() public view returns (uint256) {
      return rate;
    }
}
