pragma solidity ^0.4.24;

library ECDSA {

    function recover(bytes32 hash, bytes sig) internal pure returns (address) {

        bytes32 r;
        bytes32 s;
        uint8 v;

        if (sig.length != 65) {
            return (address(0));
        }

        assembly {
            r := mload(add(sig, 32))
            s := mload(add(sig, 64))
            v := byte(0, mload(add(sig, 96)))
        }

        if (v < 27) {
            v += 27;
        }

        if (v != 27 && v != 28) {
            return (address(0));
        } else {

            return ecrecover(hash, v, r, s);
        }
    }

}

contract LuckySeven {
    event DiceRolled(address, uint256);
    event EventLog(string, uint256, uint256, string);
    function balanceOf(address) public view returns (uint256);
    mapping(address => uint256);
    function topup() external payable;
    using ECDSA for bytes32;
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
    bytes32 public completeBet;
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
        topup();
    }
    function setPaused(bool _paused) external onlyOwner {
      paused = _paused;
    }
    function withdraw(uint256 amount) external {

        require(amount > 0);

        require(balances[msg.sender] >= amount);

        balances[msg.sender] = sub(balance, amount);

        msg.sender.transfer(amount);
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
      assert(b <= a);
      return a - b;
    }
    function placeBet(uint256 value, uint256 result) external whenNotPaused {

        require(value >= minBet && value <= maxBet);

        require(result >= 1 && result <= 3);

        require(diceRolled[msg.sender] == false);

        require(betAmount[msg.sender] == 0);

        require(balances[msg.sender] >= value);

        balances[msg.sender] = sub(balanceOf(msg.sender),value);

        balances[house] = add(balances[house],value);

        pendingBetsBalance = add(pendingBetsBalance,value);

        betValue[msg.sender] = value;

        betAmount[msg.sender] = value;

        totalBetsByAddress[msg.sender] = add(totalBetsByAddress[msg.sender],1);

        emit EventLog('bet-placed',value,0,'bet-placed');
    }
    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
    function topup() external payable {

        require(msg.value > 0);

        balances[msg.sender] = safeAdd(balances[msg.sender], msg.value);
    }
    function safeAdd(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x + y) >= x);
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
        balances[house] = safeAdd(balances[house], amount);
    }
    function setMaxBet(uint256 _maxBet) external onlyOwner {
        maxBet = _maxBet;
    }
    function setMinBet(uint256 _minBet) external onlyOwner {
      minBet = _minBet;
    }
    function rollDice(bytes _signature) external whenNotPaused {
        bytes32 hashedMessage = keccak256(_signature);

        require(diceRolled[msg.sender] == false);

        require(betAmount[msg.sender] != 0);

        diceRolled[msg.sender] = true;

        betSignature[msg.sender] = _signature;

        betValue[msg.sender] = uint256(hashedMessage[0]) % 10 + 1;

        totalDiceRollsByAddress[msg.sender] = safeAdd(totalDiceRollsByAddress[msg.sender], 1);

        emit DiceRolled(msg.sender, betValue[msg.sender]);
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

