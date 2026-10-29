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

contract LuckySeven {
    using SafeMath for uint256;
    address public owner;
    uint256 public minBet;
    uint256 public maxBet;
    bool public paused;
    address public signer;
    address public house;
    mapping(address => uint256) public balances;
    mapping(address => bool) public diceRolled;
    mapping(address => string) public betSignature;
    mapping(address => uint256) public betAmount;
    mapping(address => uint256) public betValue;
    mapping(address => uint256) public totalDiceRollsByAddress;
    mapping(address => uint256) public totalBetsByAddress;
    mapping(address => uint256) public totalBetsWonByAddress;
    mapping(address => uint256) public totalBetsLostByAddress;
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

    function () external payable {
        deposit();
    }
    function deposit() internal {
        require(msg.value > 0);

        balances[msg.sender] = balances[msg.sender].add(msg.value);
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
    function placeBet(uint256 value, uint256 result) external whenNotPaused {
        require(value >= minBet && value <= maxBet);
        require(result >= 1 && result <= 3);

        require(diceRolled[msg.sender] == false);
        require(betAmount[msg.sender] == 0);
        require(balances[msg.sender] >= value);

        balances[msg.sender] = balances[msg.sender].sub(value);
        balances[house] = balances[house].add(value);
        pendingBetsBalance = pendingBetsBalance.add(value);

        betValue[msg.sender] = result;
        betAmount[msg.sender] = value;
        totalBetsByAddress[msg.sender] = totalBetsByAddress[msg.sender].add(1);

        emit EventBetPlaced(msg.sender, value, "bet-placed");
    }
    function topup() external payable {
        require(msg.value > 0);

        balances[msg.sender] = balances[msg.sender].add(msg.value);
    }
    function setSigner(address _signer) external onlyOwner {
        signer = _signer;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function setHouse(address _house) external onlyOwner {
        uint256 balance = balances[house];
        balances[house] = 0;
        house = _house;
        balances[house] = balances[house].add(balance);
    }
    function setMaxBet(uint256 _maxBet) external onlyOwner {
        maxBet = _maxBet;
    }
    function setMinBet(uint256 _minBet) external onlyOwner {
        minBet = _minBet;
    }
    function rollDice(bytes _signature) external whenNotPaused {
        require(keccak256(_signature) != keccak256(""));
        require(betAmount[msg.sender] != 0);
        diceRolled[msg.sender] = true;
        betSignature[msg.sender] = string(_signature);

        totalDiceRollsByAddress[msg.sender] = totalDiceRollsByAddress[msg.sender].add(1);

        emit DiceRolled(msg.sender, "dice-rolled");
    }
    function completeBet(bytes32 _betId) external view returns(string, uint256){
        require(diceRolled[msg.sender]);
        require(now > block.timestamp.add(1 hours));
        require(blockhash(block.number.sub(1)) == betSignature[msg.sender].substring(2));

        uint256 value = betValue[msg.sender];
        uint256 amount = betAmount[msg.sender];

        delete betSignature[msg.sender];
        delete betAmount[msg.sender];
        delete betValue[msg.sender];
        delete diceRolled[msg.sender];

        if(value == 7){
            return ("Lucky Seven!", amount.mul(33).div(10));
        } else if(value < 7){
            return ("Below Seven", amount.div(2));
        } else{
            return ("Above Seven", amount);
        }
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

