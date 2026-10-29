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

contract Ownable {
    address public owner;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    constructor() public {
        owner = msg.sender;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

contract Pausable is Ownable {
    event Pause();
    event Unpause();

    bool public paused = false;

    modifier whenNotPaused() {
      require(!paused);
      _;
    }

    modifier whenPaused() {
      require(paused);
      _;
    }

    function pause() onlyOwner whenNotPaused public {
      paused = true;
      emit Pause();
    }

    function unpause() onlyOwner whenPaused public {
      paused = false;
      emit Unpause();
    }
}

contract Token is Ownable, Pausable {
    using SafeMath for uint256;
    address public controller;
    mapping(address => bool) controllers;
    string public motd;
    uint256 public totalSupply;
    bool public finalized = false;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyPayloadSize(uint numwords) {
       assert(msg.data.length == numwords * 32 + 4);
       _;
    }
    modifier onlyController() {
      require(controllers[msg.sender] || msg.sender == owner);
      _;
    }
    modifier canCall() {
      require(!paused && !finalized);
      _;
    }
    modifier canFinalize() {
      require(finalized);
      _;
    }
    modifier cannotFinalize() {
      require(!finalized);
      _;
    }
    modifier onlyOwnerOrController() {
      require(owner == msg.sender || controllers[msg.sender]);
      _;
    }

    function setController(address _controller) public onlyOwner {
      controller = _controller;
      controllers[_controller] = true;
    }
    function controllerApprove(address _owner, address _spender, uint256 _value) public onlyController returns (bool success) {
      allowed[_owner][_spender] = _value;
      emit Approval(_owner, _spender, _value);
      return true;
    }
    function controllerTransfer(address _from, address _to, uint256 _value) public onlyController returns (bool success) {
      balances[_from] = balances[_from].sub(_value);
      balances[_to] = balances[_to].add(_value);
      emit Transfer(_from, _to, _value);
      return true;
    }
    function transfer(address _to, uint256 _value) canCall public returns (bool success) {
      return super.transfer(_to, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) canCall public returns (bool success) {
      return super.transferFrom(_from, _to, _value);
    }
    function approve(address _spender, uint256 _value) canCall public returns (bool success) {
      return super.approve(_spender, _value);
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
      return balances[_owner];
    }
    function burn(uint256 _value) public returns (bool success) {
      require(balances[msg.sender] >= _value);
      balances[msg.sender] = balances[msg.sender].sub(_value);
      totalSupply = totalSupply.sub(_value);
      emit Transfer(msg.sender, address(0), _value);
      return true;
    }
    function finalize() public onlyOwner canFinalize {
      finalized = true;
    }
    function setMotd(string _motd) public onlyOwner {
      motd = _motd;
    }
    function name() public pure returns (string _name) {
      return "Education";
    }
    function decimals() public constant returns (uint8 decimalPlaces) {
      return DECIMALS;
    }
    function unpause() onlyOwner whenPaused public {
      paused = false;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public whenNotPaused returns (bool success) {
      return super.decreaseApproval(_spender, _subtractedValue);
    }
    function claimTokens(ERC20Basic token, address _to) public onlyOwner returns (bool success) {
      return token.transfer(_to, token.balanceOf(this));
    }
    function acceptOwnership() public {
      if (msg.sender == controller) {
        owner = controller;
      }
    }
    function pause() onlyOwner public {
      paused = true;
    }
    function symbol() public view returns (string) {
      return SYMBOL;
    }
    function changeOwner(address _newOwner) public onlyOwner {
      owner = _newOwner;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
      return super.increaseApproval(_spender, _addedValue);
    }
}

contract MotivCoinToken is Token {
    string public constant NAME = "Motiv Coin";
    string public constant SYMBOL = "MOTV";
    uint8 public constant DECIMALS = 8;
    uint256 public constant INITIAL_SUPPLY = 1000000000 * (10 ** uint256(DECIMALS));
    constructor() public {
      totalSupply = INITIAL_SUPPLY;
      balances[msg.sender] = totalSupply;
      emit Transfer(address(0), msg.sender, totalSupply);
    }
}

