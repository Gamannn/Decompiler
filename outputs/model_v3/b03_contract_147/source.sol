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
    address private newOwner;
    address public signer;
    address public house;
    mapping (address => uint256) public balances;
    mapping (address => bool) public diceRolled;
    mapping (address => string) public betSignature;
    mapping (address => uint256) public betAmount;
    mapping (address => uint256) public betValue;
    mapping (address => uint256) public totalDiceRollsByAddress;
    mapping (address => uint256) public totalBetsWonByAddress;
    mapping (address => uint256) public totalBetsLostByAddress;
    mapping (address => uint256) public totalBetsByAddress;
    uint256 public pendingBetsBalance;
    uint256 public belowSevenBets;
    uint256 public aboveSevenBets;
    uint256 public luckySevenBets;
    uint256 public betsWon;
    uint256 public betsLost;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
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
    modifier onlySignerOrOwner {
        require(msg.sender == signer || msg.sender == owner);
        _;
    }

    function () external payable {
        deposit();
    }
    function deposit() internal {
        require(msg.value > 0);

        balances[msg.sender] = balances[msg.sender].add(msg.value);
    }
    function diceRolled(address _player) public view returns (bool) {
        return diceRolled[_player];
    }
    function setPaused(bool _paused) external onlyOwner {
        paused = _paused;
    }
    function totalBetsByAddress(address _addr) public view returns (uint256) {
        return totalBetsByAddress[_addr];
    }
    function betValue(address _player) public view returns (uint256) {
        return betValue[_player];
    }
    function balances(address _player) public view returns (uint256) {
        return balances[_player];
    }
    function withdraw(uint256 _amount) external {
        require(_amount > 0);

        require(balances[msg.sender] >= _amount);

        balances[msg.sender] = balances[msg.sender].sub(_amount);

        msg.sender.transfer(_amount);
    }
    function betAmount(address _player) public view returns (uint256) {
        return betAmount[_player];
    }
    function totalDiceRollsByAddress(address _addr) public view returns (uint256) {
        return totalDiceRollsByAddress[_addr];
    }
    function topup() external payable {
        require(msg.value > 0);

        balances[msg.sender] = balances[msg.sender].add(msg.value);
    }
    function setSigner(address _signer) external onlyOwner {
        signer = _signer;
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipTransferred(owner, address(0));
        owner = address(0);
    }
    function setHouse(address _house) external onlyOwner {
        balances[house] = balances[house].add(balances[_house]);
        house = _house;
        balances[house] = balances[house].sub(balances[_house]);
    }
    function setMaxBet(uint256 _maxBet) external onlyOwner {
        maxBet = _maxBet;
    }
    function setMinBet(uint256 _minBet) external onlyOwner {
        minBet = _minBet;
    }
    function betSignature(address _sender) external view returns(string) {
        return betSignature[_sender];
    }
    function completeBet(bytes32 _betId) external view returns (string, uint256) {
        return (betSignature[msg.sender], betValue[msg.sender]);
    }
    function totalBetsWonByAddress(address _addr) public view returns (uint256) {
        return totalBetsWonByAddress[_addr];
    }
    function totalBetsLostByAddress(address _addr) public view returns (uint256) {
        return totalBetsLostByAddress[_addr];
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
