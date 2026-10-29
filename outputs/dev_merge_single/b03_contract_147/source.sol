pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

contract LuckySeven {
    using SafeMath for uint256;
    address public owner;
    uint256 public minBet = 0.001 ether;
    uint256 public maxBet = 0.1 ether;
    bool public paused = false;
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
    uint256 public pendingBetsBalance = 0;
    uint256 public belowSevenBets = 0;
    uint256 public aboveSevenBets = 0;
    uint256 public luckySevenBets = 0;
    uint256 public betsWon = 0;
    uint256 public betsLost = 0;
    bytes32 public completeBet;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier whenNotPaused() {
        require(!paused);
        _;
    }
    modifier whenPaused() {
        require(paused);
        _;
    }
    event LogBetPlaced(uint256 amount, uint256 result, string eventType);

    function () external payable {
        deposit();
    }
    function deposit() private {
        require(msg.value > 0);
        balances[msg.sender] = msg.value.add(balances[msg.sender]);
    }
    function setPaused(bool _paused) external onlyOwner {
        paused = _paused;
    }
    function withdraw(uint256 amount) external {
        require(amount > 0);
        require(balances[msg.sender] >= amount);

        balances[msg.sender] = balances[msg.sender].sub(amount);
        msg.sender.transfer(amount);
    }
    function placeBet(uint256 value, uint256 sides) external whenNotPaused payable {
        require(value >= minBet && value <= maxBet);
        require(sides >= 1 && sides <= 3);
        require(diceRolled[msg.sender] == false);
        require(betAmount[msg.sender] == 0);
        require(balances[msg.sender] >= value);

        balances[msg.sender] = balances[msg.sender].sub(value);
        balances[house] = balances[house].add(value);
        pendingBetsBalance = pendingBetsBalance.add(value);

        betValue[msg.sender] = value;
        betAmount[msg.sender] = value;
        totalBetsByAddress[msg.sender] = totalBetsByAddress[msg.sender].add(1);

        emit LogBetPlaced(value, 0, "bet-placed");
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
        balances[house] = amount.add(0.0001 ether);
    }
    function setMaxBet(uint256 _maxBet) external onlyOwner {
        maxBet = _maxBet;
    }
    function setMinBet(uint256 _minBet) external onlyOwner {
        minBet = _minBet;
    }
    function rollDice(bytes _signature) external whenNotPaused {
        require(keccak256(_signature) == betSignature[msg.sender]);
        require(betAmount[msg.sender] != 0);
        diceRolled[msg.sender] = true;
        betSignature[msg.sender] = "";
        emit DiceRolled(msg.sender, 0);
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

