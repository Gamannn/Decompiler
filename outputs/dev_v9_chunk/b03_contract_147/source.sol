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
    function setPaused(bool _paused) public onlyOwner {
        paused = _paused;
    }
    function withdraw(uint256 _value) public {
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
    function setSigner(address _newSigner) public onlyOwner {
        signer = _newSigner;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function setHouse(address _house) external onlyOwner {
        uint256 amount = balances[house];
        balances[house] = 0;
        house = _house;
        balances[house] = balances[house].add(amount);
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
    function completeBet(bytes32 _r) public view returns(string, uint256){
        require(betSignature[msg.sender].length > 0);

        require(keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", keccak256(abi.encodePacked(this, msg.sender)))) == keccak256(abi.encodePacked(_r)));

        require(diceRolled[msg.sender]);

        uint256 randomNumber = uint256(keccak256(abi.encodePacked(block.difficulty, block.timestamp, msg.sender))) % 36 + 1;

        uint256 amountToReturn = betAmount[msg.sender];

        if(randomNumber < 7){

            amountToReturn = amountToReturn.mul(2);
            betsWon += 1;
            totalBetsWonByAddress[msg.sender] += 1;
        } else if(randomNumber > 28){

            amountToReturn = 0;
            betsLost += 1;
            totalBetsLostByAddress[msg.sender] += 1;
        } else if(randomNumber >= 7 && randomNumber <= 28){

            betsWon += 1;
            totalBetsWonByAddress[msg.sender] += 1;
            luckySevenBets += 1;
        }

        if(amountToReturn > 0){
            totalDiceRollsByAddress[msg.sender] += 1;
        }

        return (betSignature[msg.sender],amountToReturn);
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

