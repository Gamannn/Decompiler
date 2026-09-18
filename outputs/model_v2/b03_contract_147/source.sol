pragma solidity ^0.4.24;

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

contract LuckySevens {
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
    mapping (address => uint256) public totalBetsByAddress;
    mapping (address => uint256) public totalBetsWonByAddress;
    mapping (address => uint256) public totalBetsLostByAddress;
    mapping (address => uint256) public totalDiceRollsByAddress;
    uint256 public pendingBetsBalance = 0;
    uint256 public belowSevenBets = 0;
    uint256 public aboveSevenBets = 0;
    uint256 public luckySevenBets = 0;
    uint256 public betsWon = 0;
    uint256 public betsLost = 0;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    event PlaceBet(
      address indexed _from,
      uint256 _betAmount,
      uint256 _betValue,
      string _signature
    );
    event RollDice(
      address indexed _from,
      uint256 _diceResult,
      uint256 _betValue,
      uint256 _betAmount,
      uint256 _totalBetsByAddress,
      uint256 _totalBetsWonByAddress,
      uint256 _totalBetsLostByAddress,
      uint256 _totalDiceRollsByAddress,
      uint256 _pendingBetsBalance,
      uint256 _belowSevenBets,
      uint256 _aboveSevenBets,
      uint256 _luckySevenBets,
      uint256 _betsWon,
      uint256 _betsLost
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
      uint256 amount = msg.value;
      require(amount > 0);

      balances[msg.sender] = balances[msg.sender].add(amount);
    }
    function diceRolled(address _address) public view returns (bool) {
      return diceRolled[_address];
    }
    function setPaused(bool _paused) external onlyOwner {
      paused = _paused;
    }
    function totalBetsByAddress(address _address) public view returns (uint256) {
      return totalBetsByAddress[_address];
    }
    function betValue(address _from) public view returns (uint256) {
      return betValue[_from];
    }
    function balances(address _address) public view returns (uint256) {
      return balances[_address];
    }
    function withdraw(uint256 _amount) external {
        require(_amount > 0);

        require(balances[msg.sender] >= _amount);

        balances[msg.sender] = balances[msg.sender].sub(_amount);

        msg.sender.transfer(_amount);
    }
    function betAmount(address _address) public view returns (uint256) {
      return betAmount[_address];
    }
    function totalDiceRollsByAddress(address _address) public view returns (uint256) {
      return totalDiceRollsByAddress[_address];
    }
    function topup() payable external {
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
      uint256 _balance = balances[house];
      balances[house] = 0;
      house = _house;
      balances[house] = balances[house].add(_balance);
    }
    function setMaxBet(uint256 _maxBet) external onlyOwner {
      maxBet = _maxBet;
    }
    function setMinBet(uint256 _minBet) external onlyOwner {
      minBet = _minBet;
    }
    function betSignature(address _from) public view returns(string) {
      return betSignature[_from];
    }
    function completeBet(bytes32 _hash) public view returns (string, uint256) {
      bytes memory signature = bytes(betSignature[msg.sender]);
      bytes32 r = bytes32(signature[0:32]);
      bytes32 s = bytes32(signature[32:64]);
      uint8 v = uint8(signature[64]);

      bytes32 hash = keccak256(abi.encodePacked(_hash));

      require(ecrecover(hash, v, r, s) == msg.sender);

      return (betSignature[msg.sender], betValue[msg.sender]);
    }
    function totalBetsWonByAddress(address _address) public view returns (uint256) {
      return totalBetsWonByAddress[_address];
    }
    function totalBetsLostByAddress(address _address) public view returns (uint256) {
      return totalBetsLostByAddress[_address];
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

// dropped 2 malformed fragment(s) from the model output
