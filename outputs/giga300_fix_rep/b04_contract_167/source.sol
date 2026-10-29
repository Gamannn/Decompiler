pragma solidity ^0.4.24;

contract EtherCraps {
    address owner;
    uint256 public currentBetLimit = 0.001 ether;
    uint256 public currentDifficulty = 1000000000000000000;
    address private winner;
    mapping (address => uint256) private playerGuesses;
    mapping (address => bool) public hasPlayerWagered;
    bool gameOpen = false;
    uint256 public ethBalance;
    event WinnerPaidOut(address _winner, uint256 _amount);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }
    event BetLimitChanged(uint256 _newLimit);
    event DonationReceived(address indexed _donator, uint256 _amount);
    event DifficultyAdjusted(uint256 _difficulty);

    function wager()
    public
    payable
    {
        require(gameOpen);
        require(tx.origin == msg.sender);
        require(msg.value == currentBetLimit);

        playerGuesses[msg.sender] = block.number;
        hasPlayerWagered[msg.sender] = true;
        emit WinnerPaidOut(msg.sender, msg.value);
    }
    function winnersPot()
    public
    view
    returns (uint256)
    {
        return address(this).balance / 2;
    }
    function play()
    public payable
    {
        if(gameOpen)
        {
            require(msg.value >= currentBetLimit);

            uint256 randomNumber = blockhash(block.number - 1);
            uint256 guess = randomNumber % 100;

            playerGuesses[msg.sender] = guess;

            if(guess <= 10)
            {
                winner = msg.sender;
                hasPlayerWagered[winner] = true;
            }

            ethBalance += msg.value;
        }
    }
    function AdjustBetAmounts(uint256 newBetLimit)
    public
    onlyOwner
    {
        currentBetLimit = newBetLimit;
        emit BetLimitChanged(currentBetLimit);
    }
    function transferAnyERC20Token(address tokenAddress, address tokenOwner, uint tokens)

    public
    onlyOwner
    returns (bool success)
    {
        return ERC20Interface(tokenAddress).transfer(tokenOwner, tokens);
    }
    function donate()
    public payable
    {
        require(gameOpen);

        ethBalance += msg.value;
        emit DonationReceived(msg.sender, msg.value);
    }
    function () public payable {}
    function AdjustDifficulty(uint256 _newDifficulty)
    public
    onlyOwner
    {
        currentDifficulty = _newDifficulty;
        emit DifficultyAdjusted(currentDifficulty);
    }
    function OpenToThePublic()
    public
    onlyOwner
    {
        gameOpen = true;
    }
}

