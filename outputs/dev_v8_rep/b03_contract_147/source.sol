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
    modifier onlySigner() {
        require(msg.sender == signer);
        _;
    }
    event LogBetPlaced(
        uint256 amount,
        uint256 value,
        string eventType
    );

    function () external payable {
        topup();
    }
    function setPaused(bool _paused) public onlyOwner {
        paused = _paused;
    }
    function withdraw(uint256 _amount) public {
        require(_amount > 0);
        require(balances[msg.sender] >= _amount);

        balances[msg.sender] = balances[msg.sender].sub(_amount);
        msg.sender.transfer(_amount);
    }
    function placeBet(uint256 _betAmount, uint256 _value)
        external
        payable
        whenNotPaused
    {
        require(minBet < _betAmount && _betAmount <= maxBet);
        require(1 < _value && _value < 4);

        require(diceRolled[msg.sender] == false);
        require(betAmount[msg.sender] == 0);
        require(balances[msg.sender] >= _betAmount);

        balances[msg.sender] = balances[msg.sender].sub(_betAmount);
        balances[house] = balances[house].add(_betAmount);
        pendingBetsBalance = pendingBetsBalance.add(_betAmount);

        betValue[msg.sender] = _value;
        betAmount[msg.sender] = _betAmount;

        totalBetsByAddress[msg.sender] += 1;

        emit LogBetPlaced(_betAmount, 0, "bet-placed");
    }
    function topup() external payable {
        require(msg.value > 0);

        balances[msg.sender] = msg.value.add(balances[msg.sender]);
    }
    function setSigner(address _newSigner) external onlyOwner {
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
        balances[house] = amount.add(balances[house]);
    }
    function setMaxBet(uint256 _maxBet) external onlyOwner {
        maxBet = _maxBet;
    }
    function setMinBet(uint256 _minBet) external onlyOwner {
        minBet = _minBet;
    }
    function rollDice(bytes32 _hashedSecret) external whenNotPaused {
        bytes memory sigV = new bytes(1);
        bytes memory sigR = new bytes(32);
        bytes memory sigS = new bytes(32);

        assembly {
           let memPtr := mload(0x40)
           sigV := mload(add(_hashedSecret, 0))
           mstore(memPtr, sigV)
           mstore(0x40, add(memPtr, 0x20))

           sigR := mload(add(_hashedSecret, 0x20))
           mstore(memPtr, sigR)
           mstore(0x40, add(memPtr, 0x40))

           sigS := mload(add(_hashedSecret, 0x44))
           mstore(memPtr, sigS)
           mstore(0x40, add(memPtr, 0x64))
        }

        require(diceRolled[msg.sender] == false);
        diceRolled[msg.sender] = true;
        betSignature[msg.sender] = keccak256(sigV, sigR, sigS);
        emit diceRolled(msg.sender);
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

