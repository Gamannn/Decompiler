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

contract LuckySeven {
    using SafeMath for uint256;
    address public owner;
    uint256 public minBet = 0.1 ether;
    uint256 public maxBet = 10 ether;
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
    uint256 public topup = 0;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    event BetPlaced(
        address indexed user,
        uint256 amount,
        uint256 value,
        bytes32 hash,
        uint256 timestamp
    );
    event BetCompleted(
        address indexed user,
        uint256 amount,
        uint256 value,
        bytes32 hash,
        uint256 timestamp,
        bool result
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
    function deposit() private {
        require(msg.value > 0);

        balances[msg.sender] = balances[msg.sender].add(msg.value);
    }
    function setPaused(bool _paused) external onlyOwner {
        paused = _paused;
    }
    function withdraw(uint256 _amount) external {
        require(_amount > 0);

        require(balances[msg.sender] >= _amount);

        balances[msg.sender] = balances[msg.sender].sub(_amount);

        msg.sender.transfer(_amount);
    }
    function setSigner(address _signer) external onlyOwner {
        signer = _signer;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipTransferred(owner, address(0));
      owner = address(0);
    }
    function setHouse(address _house) external onlyOwner {
        uint256 balance = balances[house];
        balances[_house] = balances[house].add(balance);
        house = _house;
        balances[house] = balances[house].add(balance);
    }
    function setMaxBet(uint256 _maxBet) external onlyOwner {
        maxBet = _maxBet;
    }
    function setMinBet(uint256 _minBet) external onlyOwner {
        minBet = _minBet;
    }
    function completeBet(bytes32 _hash) external returns (string, bool) {
        require(diceRolled[msg.sender]);
        require(now > (betValue[msg.sender] + 1 hours));
        require(keccak256(betSignature[msg.sender]) == _hash);

        uint256 value = betValue[msg.sender];
        uint256 amount = betAmount[msg.sender];

        delete betSignature[msg.sender];
        delete betAmount[msg.sender];
        delete betValue[msg.sender];
        delete diceRolled[msg.sender];

        if(value == 7){
            luckySevenBets += 1;
            betsWon += 1;
            return ("Lucky Seven!", true);
        } else if(value < 7){
            belowSevenBets += 1;
            betsWon += 1;
            return ("Below Seven!", true);
        } else{
            aboveSevenBets += 1;
            betsLost += 1;
            return ("Above Seven!", false);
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

// dropped 2 malformed fragment(s) from the model output
