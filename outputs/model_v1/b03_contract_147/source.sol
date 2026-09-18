pragma solidity ^0.4.24;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract LuckySeven {
    using SafeMath for uint256;
    address public owner;
    uint256 public minBet = 0.01 ether;
    uint256 public maxBet = 0.1 ether;
    bool public paused = false;
    address public signer;
    address public house;
    mapping(address => uint256) public balances;
    mapping(address => bool) public diceRolled;
    mapping(address => string) public betSignature;
    mapping(address => uint256) public betAmount;
    mapping(address => uint256) public betValue;
    mapping(address => uint256) public totalBetsByAddress;
    mapping(address => uint256) public totalBetsWonByAddress;
    mapping(address => uint256) public totalBetsLostByAddress;
    mapping(address => uint256) public totalDiceRollsByAddress;
    uint256 public luckySevenBets = 0;
    uint256 public aboveSevenBets = 0;
    uint256 public belowSevenBets = 0;
    uint256 public betsWon = 0;
    uint256 public betsLost = 0;
    uint256 public pendingBetsBalance = 0;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlySigner() {
      require(msg.sender == signer);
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

    function () payable external {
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
    function topup() payable public {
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
      balances[house] = balances[house].add(balances[_house]);
      house = _house;
      betAmount[house] = betAmount[house].add(betAmount[house]);
    }
    function setMaxBet(uint256 _maxBet) external onlyOwner {
      maxBet = _maxBet;
    }
    function setMinBet(uint256 _minBet) external onlyOwner {
      minBet = _minBet;
    }
    function completeBet(bytes32 _betId) external view returns (string, uint256) {
      bytes32 r = keccak256(abi.encodePacked(_betId, "r"));
      bytes32 s = keccak256(abi.encodePacked(_betId, "s"));
      bytes32 v = keccak256(abi.encodePacked(_betId, "v"));

      if (ecrecover(r, v, s) != msg.sender) revert();

      return (betSignature[msg.sender], betValue[msg.sender]);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}

// dropped 2 malformed fragment(s) from the model output
