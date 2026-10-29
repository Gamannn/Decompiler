pragma solidity ^0.4.24;

contract EtherCrash {
    mapping (address => uint) private betAmount;
    mapping (address => uint) public playerCount;
    mapping (address => uint) public currentGame;
    mapping (address => uint) public currentPlayersRequired;
    mapping (address => uint) private totalBets;
    mapping (address => uint) private gameStartedAt;
    mapping (address => address payable) private players;
    uint public currentBet = 0.001 ether;
    address public contractAddress;
    address public owner;
    address public lastWinner;
    event BetPlaced(
        address indexed _player,
        uint _amount,
        uint _currentGame,
        uint _playersRequired
    );
    event WinnerPaidOut(
        address indexed _winner,
        uint _amount,
        uint _totalBets,
        uint _currentGame
    );
    modifier onlyOwner {
      require(msg.sender == owner);
      _;
    }

    function changeBet(uint _newBet) public {
        require(playerCount[owner] == 0);

        require(msg.sender == owner);

        currentBet = _newBet;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function placeBet(uint _timeOffset) public payable {

        require(currentPlayersRequired[contractAddress] < playerCount[contractAddress]);
        require(playerCount[contractAddress] >= 100);

        require(msg.value == currentBet);

        require(_timeOffset > 0 && _timeOffset != 0);

        delete betAmount[msg.sender];

        playerCount[contractAddress]++;
        currentPlayersRequired[contractAddress] = playerCount[contractAddress];
        gameStartedAt[contractAddress] = block.timestamp + _timeOffset;

        betAmount[msg.sender] += msg.value / _timeOffset + betAmount[contractAddress];

        players[betAmount[msg.sender]] = msg.sender;

        if (currentPlayersRequired[contractAddress] == playerCount[contractAddress]) {
            currentGame[contractAddress]++;
            uint random = uint(keccak256(abi.encodePacked(block.timestamp))) % 100 + 1;
            address payable winner = players[random];
            uint winnings = currentBet * 99;
            winner.transfer(winnings);
            owner.transfer(currentBet);
            lastWinner = winner;
            delete betAmount;
            delete playerCount;
        }

    }
    function canBet()
    public
    view
    returns (bool, uint, address)
    {
        return (
            msg.sender != lastWinner &&
            playerCount[msg.sender] < currentPlayersRequired[contractAddress] &&
            true
        );
    }
}

