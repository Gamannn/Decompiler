pragma solidity ^0.4.24;

library SafeMath {

  function mul(uint256 _a, uint256 _b) internal pure returns (uint256 c) {

    if (_a == 0) {
      return 0;
    }

    c = _a * _b;
    assert(c / _a == _b);
    return c;
  }

  function div(uint256 _a, uint256 _b) internal pure returns (uint256) {

    return _a / _b;
  }

  function sub(uint256 _a, uint256 _b) internal pure returns (uint256) {
    assert(_b <= _a);
    return _a - _b;
  }

  function add(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
    c = _a + _b;
    assert(c >= _a);
    return c;
  }
}

interface IERC20 {
  function totalSupply() public view returns (uint256);

  function balanceOf(address _who) public view returns (uint256);

  function allowance(address _owner, address _spender)
    public view returns (uint256);

  function transfer(address _to, uint256 _value) public returns (bool);

  function approve(address _spender, uint256 _value)
    public returns (bool);

  function transferFrom(address _from, address _to, uint256 _value)
    public returns (bool);

  event Transfer(
    address indexed from,
    address indexed to,
    uint256 value
  );

  event Approval(
    address indexed owner,
    address indexed spender,
    uint256 value
  );
}

contract DiceGame {
    using SafeMath for uint256;
    address public owner;
    uint256 public minBet;
    uint256 public maxBet;
    bool public paused;
    address public signer;
    address public house;
    mapping (address => uint256) public balances;
    mapping (address => bool) public diceRolled;
    mapping (address => string) public betSignature;
    mapping (address => uint256) public betAmount;
    mapping (address => uint256) public betValue;
    mapping (address => uint256) public totalDiceRollsByAddress;
    mapping (address => uint256) public totalBetsByAddress;
    mapping (address => uint256) public totalBetsWonByAddress;
    mapping (address => uint256) public totalBetsLostByAddress;
    uint256 public pendingBetsBalance;
    uint256 public belowSevenBets;
    uint256 public aboveSevenBets;
    uint256 public luckySevenBets;
    uint256 public betsWon;
    uint256 public betsLost;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    event BetPlaced(address indexed player, uint256 value, uint256 timestamp);
    event BetCompleted(address indexed player, uint256 value, uint256 result, uint256 timestamp);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyNotPaused() {
        require(!paused);
        _;
    }
    modifier onlyPaused {
        require(paused);
        _;
    }
    modifier onlySigner() {
        require(msg.sender == signer);
        _;
    }

    function () external payable {
        topup();
    }
    function setPaused(bool _paused) external onlyOwner {
        paused = _paused;
    }
    function withdraw(uint256 _value) external {
        require(_value > 0);
        require(balances[msg.sender] >= _value);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        msg.sender.transfer(_value);
    }
    function placeBet(uint256 _value, uint256 _result) external onlyNotPaused {
        require(minBet < _value && _value <= maxBet);
        require(1 <= _result && _result <= 3);

        require(diceRolled[msg.sender] == false);
        require(betAmount[msg.sender] == 0);
        require(balances[msg.sender] >= _value);

        balances[house] = balances[house].add(_value.sub(_value.div(10)));
        balances[house] = balances[house].sub(_value);
        pendingBetsBalance = pendingBetsBalance.add(_value);
        betValue[msg.sender] = _value;
        betAmount[msg.sender] = _value;
        totalBetsByAddress[msg.sender] = totalBetsByAddress[msg.sender].add(1);
        emit BetPlaced(msg.sender, _value, now);
    }
    function topup() external payable {
        require(msg.value > 0);

        balances[msg.sender] = msg.value.add(balances[msg.sender]);
    }
    function setSigner(address _signer) external onlyOwner {
        signer = _signer;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function setHouse(address _house) external onlyOwner {
        uint256 amount = balances[house];
        balances[house] = 0;
        house = _house;
        balances[house] = amount.add(balances[house]);
    }
    function setMaxBet(uint256 _maxBet) external onlyOwner {
        maxBet = _maxBet;
    }
    function setMinBet(uint256 _minBet) external onlyOwner {
        minBet = _minBet;
    }
    function rollDice(bytes _sig) external onlyNotPaused {
        require(betSignature[msg.sender] != "");
        require(betAmount[msg.sender] != 0);

        diceRolled[msg.sender] = true;

        emit BetCompleted(msg.sender, betValue[msg.sender], uint8(sha3(keccak256(_sig), keccak256(_sig))[11]), now);
    }
    function completeBet(bytes32 _rnsig) public view returns (uint256, uint256) {
        uint256 randomNumber;
        uint256 result;

        bytes32 rnsig = keccak256(abi.encodePacked(msg.sender));

        if (
            betSignature[msg.sender].length != 0 &&
            !diceRolled[msg.sender] &&
            balances[msg.sender] > 0 &&
            betAmount[msg.sender] > 0 &&
            betValue[msg.sender] > 0 &&
            rnsig == keccak256(abi.encodePacked(betSignature[msg.sender]))
        ) {

            delete betSignature[msg.sender];

            randomNumber = getRandomNumber();

            result = getResult(randomNumber);

            emit BetCompleted(msg.sender, betValue[msg.sender], result, now);

            return (randomNumber, result);
        } else {
            revert();
        }
    }
    function getRandomNumber() internal view returns (uint256) {
        return uint256(keccak256(abi.encodePacked(blockhash(block.number - 1), block.timestamp, msg.sender)));
    }
    function getResult(uint256 _randomNumber) internal view returns (uint256) {
        uint256 result;

        if (_randomNumber < 1000000000000000000) {
            result = 1;
        } else if (_randomNumber < 2000000000000000000) {
            result = 2;
        } else if (_randomNumber < 3000000000000000000) {
            result = 3;
        } else if (_randomNumber < 4000000000000000000) {
            result = 4;
        } else if (_randomNumber < 5000000000000000000) {
            result = 5;
        } else if (_randomNumber < 6000000000000000000) {
            result = 6;
        } else if (_randomNumber < 7000000000000000000) {
            result = 7;
        } else if (_randomNumber < 8000000000000000000) {
            result = 8;
        } else if (_randomNumber < 9000000000000000000) {
            result = 9;
        } else if (_randomNumber < 10000000000000000000) {
            result = 10;
        } else if (_randomNumber < 11000000000000000000) {
            result = 11;
        } else if (_randomNumber < 12000000000000000000) {
            result = 12;
        }

        return result;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
}

