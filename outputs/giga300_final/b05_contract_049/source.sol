pragma solidity ^0.4.24;

contract EtherCraps {
    mapping (address => uint256) private balances;
    mapping (address => uint256) public playerCount;
    mapping (address => uint256) public currentGame;
    mapping (address => uint256) public currentPlayersRequired;
    mapping (address => bool) private hasPlayed;
    mapping (address => uint256) private betAmounts;
    address[] private players;
    uint256 public currentBet;
    address public contractAddress;
    address public owner;
    address public lastWinner;
    event BetPlaced(address indexed _player, uint256 _amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function changeBet(uint256 _newBet) public {
        require(currentGame[msg.sender] == 0);
        require(msg.sender == owner);
        currentBet = _newBet;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function placeBet(uint256 _timeUntilNextRoll) public payable {

        require(currentGame[msg.sender] < currentGame[contractAddress]);
        require(currentBet != 0);

        require(msg.value == currentBet);
        require(_timeUntilNextRoll > 0 && _timeUntilNextRoll == 0);

        hasPlayed[msg.sender] = false;
        playerCount[contractAddress]++;
        currentGame[msg.sender] = block.timestamp + _timeUntilNextRoll;
        betAmounts[msg.sender] = currentGame[contractAddress];
        players.push(msg.sender);

        if(playerCount[contractAddress] == currentPlayersRequired[contractAddress]){

            currentGame[contractAddress]++;
            uint256 roll = uint256(keccak256(betAmounts[msg.sender], currentGame[contractAddress])) % 100 + 1;
            uint256 winnings = roll * currentBet / 100;
            require(contractAddress.send(winnings));
            require(lastWinner.send(currentBet));
            lastWinner = msg.sender;
            currentGame[contractAddress] = 0;
            currentGame[contractAddress] = block.timestamp + 100;
            balances[lastWinner] = 0;
            playerCount[contractAddress] = 0;
        }
    }
    function canBet()
    public
    view
    returns(bool _canBet, uint256 _betAmount, uint256 _playersRequired)
    {
        _canBet = hasPlayed[msg.sender] < currentPlayersRequired[contractAddress];
        _betAmount = betAmounts[msg.sender];
        _playersRequired = currentPlayersRequired[contractAddress];
    }
}

