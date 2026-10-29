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
    uint256 public minBet;
    uint256 public maxBet;
    bool public paused;
    address public signer;
    address public house;
    mapping (address => bool) public diceRolled;
    mapping (address => string) public betSignature;
    mapping (address => uint256) public betAmount;
    mapping (address => uint256) public betValue;
    mapping (address => uint256) public totalBetsByAddress;
    mapping (address => uint256) public totalBetsWonByAddress;
    mapping (address => uint256) public totalBetsLostByAddress;
    mapping (address => uint256) public totalDiceRollsByAddress;
    uint256 public pendingBetsBalance;
    uint256 public belowSevenBets;
    uint256 public aboveSevenBets;
    uint256 public luckySevenBets;
    uint256 public betsWon;
    uint256 public betsLost;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    event BetPlaced(
        address indexed user,
        uint256 value,
        uint256 amount,
        bytes32 signature
    );
    event BetCompleted(
        address indexed user,
        uint256 value,
        uint256 amount,
        bytes32 signature,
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
    modifier whenPaused {
        require(paused);
        _;
    }

    function () external payable {
        deposit();
    }
    function deposit() private {
        require(msg.value > 0);

        totalBetsByAddress[msg.sender] = totalBetsByAddress[msg.sender].add(msg.value);
    }
    function setPaused(bool _paused) external onlyOwner {
        paused = _paused;
    }
    function balances(address _user) view public returns (uint256) {
        return betAmount[_user];
    }
    function withdraw(uint256 _value) external {
        require(_value > 0);

        require(betAmount[msg.sender] >= _value);

        betAmount[msg.sender] = betAmount[msg.sender].sub(_value);

        msg.sender.transfer(_value);
    }
    function placeBet(uint256 _value, uint8 _result) external whenNotPaused {
        require(_value >= minBet && _value <= maxBet);
        require(_result >= 1 && _result <= 3);

        require(diceRolled[msg.sender] == false);
        require(betAmount[msg.sender] == 0);
        require(totalBetsByAddress[msg.sender] < _value);

        totalBetsByAddress[msg.sender] = totalBetsByAddress[msg.sender].add(_value);
        diceRolled[msg.sender] = true;
        betAmount[msg.sender] = _value;
        betValue[msg.sender] = _result;
        pendingBetsBalance = pendingBetsBalance.add(_value);
        emit BetPlaced(msg.sender, _value, 0, "");
    }
    function topup() external payable {
        require(msg.value > 0);

        totalBetsByAddress[msg.sender] = totalBetsByAddress[msg.sender].add(msg.value);
    }
    function setSigner(address _newSigner) external onlyOwner {
        signer = _newSigner;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipTransferred(owner, address(0));
      owner = address(0);
    }
    function setHouse(address _house) external onlyOwner {
        uint256 balance = betAmount[signer];
        betAmount[signer] = 0;
        house = _house;
        betAmount[house] = betAmount[house].add(balance);
    }
    function setMaxBet(uint256 _maxBet) external onlyOwner {
        maxBet = _maxBet;
    }
    function setMinBet(uint256 _minBet) external onlyOwner {
        minBet = _minBet;
    }
    function rollDice(bytes _sig) whenNotPaused public {
        bytes32 randomHash = keccak256(abi.encodePacked(_sig));
        require(betSignature[randomHash] == false);

        betSignature[randomHash] = true;

        require(betAmount[msg.sender] != 0);
        diceRolled[msg.sender] = true;
        betValue[msg.sender] = betAmount[msg.sender].add(1 ether);
        totalDiceRollsByAddress[msg.sender] = totalDiceRollsByAddress[msg.sender].add(1);
        emit BetCompleted(msg.sender, betValue[msg.sender], betAmount[msg.sender], randomHash, false);
    }
    function completeBet(bytes32 _signature) public returns (string, bool) {
        require(betValue[msg.sender] > 0);

        bytes32 r;
        bytes32 s;
        uint8 v;

        assembly {
            let dataCopy := mload(_signature)

            r := mload(add(_signature, 0x20))
            s := mload(add(_signature, 0x40))
            v := byte(0, mload(add(_signature, 0x60)))
        }

        address signerAddress = ecrecover(
            keccak256("\x19Ethereum Signed Message:\n32", betValue[msg.sender]),
            v,
            r,
            s
        );

        require(signerAddress != address(0));
        require(signerAddress == betSignature[msg.sender]);
        require(diceRolled[msg.sender]);

        uint256 value = betValue[msg.sender];
        uint256 amount = betAmount[msg.sender];

        delete betValue[msg.sender];
        delete betAmount[msg.sender];
        delete betSignature[msg.sender];
        delete diceRolled[msg.sender];

        if (value == 7) {
            luckySevenBets += 1;
            betsWon += 1;
            value = amount.mul(7);
            msg.sender.transfer(value);
        } else if (value < 7) {
            belowSevenBets += 1;
            betsLost += 1;
            value = amount.mul(5);
            house.transfer(value);
        } else {
            aboveSevenBets += 1;
            betsLost += 1;
            value = amount.mul(5);
            house.transfer(value);
        }

        emit BetCompleted(msg.sender, value, amount, _signature, value == amount);

        return ("Transaction completed.", value == amount);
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
