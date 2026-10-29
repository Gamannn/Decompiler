pragma solidity ^0.4.24;

contract EtherCraps {
    mapping(address => uint) private betAmount;
    mapping(address => uint) public playerCount;
    mapping(address => uint) public currentGame;
    mapping(address => uint) public currentPlayersRequired;
    mapping(address => uint) private gameStartedAt;
    mapping(address => uint) private playersInCurrentGame;
    mapping(address => address) private players;
    uint public currentBet = 0.001 ether;
    address public contractAddress;
    address public owner;
    address public lastWinner;
    event BetPlaced(
        address indexed _player,
        uint _amount,
        uint _gameNumber,
        uint _playersInCurrentGame
    );
    event GameWon(
        address indexed _winner,
        uint _amount,
        uint _gameNumber
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function changeBet(uint _newBet) public {
        require(playerCount[contractAddress] == 0);
        require(msg.sender == owner);

        currentBet = _newBet;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function OwnershipTransferred(address indexed previousOwner, address indexed newOwner) public;
    function placeBet(uint _timeOffset) external payable {

        require(gameStartedAt[contractAddress] < currentGame[msg.sender]);
        require(playerCount[contractAddress] >= 100);

        require(msg.value == currentBet);

        require(_timeOffset > 0 && _timeOffset != 0);

        playersInCurrentGame[msg.sender] = 0;
        playerCount[contractAddress]++;
        currentPlayersRequired[msg.sender] = currentGame[contractAddress];
        gameStartedAt[contractAddress] = block.timestamp + _timeOffset;
        betAmount[msg.sender] += msg.value / gameStartedAt[contractAddress];

        players[playerCount[contractAddress]] = msg.sender;

        if(currentPlayersRequired[contractAddress] == playerCount[contractAddress]){

            currentGame[contractAddress]++;
            gameStartedAt[contractAddress] = block.timestamp + 100;
            address winner = players[(uint(keccak256(abi.encodePacked(block.timestamp))) % 100) + 1];
            winner.transfer(currentBet * 99);
            owner.transfer(currentBet);
            lastWinner = winner;
            currentGame[contractAddress] = 0;
            playerCount[contractAddress] = 0;
        }

    }
    function canBet()
    public
    view
    returns(bool canPlaceBet, uint playersInCurrentGame, uint gameNumber)
    {
        return (
            msg.sender != lastWinner &&
            playersInCurrentGame < currentPlayersRequired[contractAddress] &&
            true
        );
    }
}

