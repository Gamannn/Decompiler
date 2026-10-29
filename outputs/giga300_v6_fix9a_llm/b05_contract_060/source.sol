pragma solidity ^0.4.24;

contract EtherLotto {
    event LogNoWinner();
    address public owner;
    string constant public _onlyAdmin_GetGameInformation = "Only Admin can Get Game Information";
    string constant internal _onlyAdmin_SetMinEntriesRequiredPerGame_ = "Only Admin can Set Min Entries Required Per Game";
    string constant public _onlyAdmin_ToggleGame = "Only Admin can Toggle Game";
    string constant public _onlyAdmin_destroy = "Only Admin can Destroy Contract";
    bool private gameActive = true;
    uint256 private minEntriesRequiredPerGame_ = 1;
    uint256 private minEntryInWei_ = 0.001 ether;
    address[] public getNumberOfBets;
    mapping(address => uint256) private betMap;
    uint256 private gameRunCounter_ = 0;
    uint256 private totalPotSize = 0;
    uint256 private potSize_ = 0;
    uint256 private winningNumber = 0;
    bool private isWinnerFound = false;
    bool private isGameEnded = false;
    bool private isGameStarted = false;
    uint256 private adminFee = 0.001 ether;
    event LogNewGame(
        uint256 gameId,
        uint256 minEntriesRequiredPerGame_,
        uint256 minEntryInWei_,
        uint256 totalPotSize,
        uint256 winningNumber
    );
    event LogPlaceBet(
        address indexed playerAddress,
        uint256 amount,
        uint256 gameId
    );
    event LogWinningNumbers(
        uint256 gameId,
        uint256 winningNumber
    );
    event LogWinner(
        address winnerAddress,
        uint256 amountWon
    );
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAdmin()
    {
        require(msg.sender == owner);
        _;
    }
    modifier onlyWhenGameIsActive()
    {
        require(gameActive);
        _;
    }
    modifier onlyWhenGameIsNotActive()
    {
        require(!gameActive);
        _;
    }
    modifier onlyWhenGameHasStarted()
    {
        require(isGameStarted);
        _;
    }
    modifier onlyWhenGameHasNotStarted()
    {
        require(!isGameStarted);
        _;
    }
    modifier onlyWhenGameHasEnded()
    {
        require(isGameEnded);
        _;
    }
    modifier onlyWhenGameHasNotEnded()
    {
        require(!isGameEnded);
        _;
    }
    modifier onlyWhenWinnerFound()
    {
        require(isWinnerFound);
        _;
    }
    modifier onlyWhenWinnerNotFound()
    {
        require(!isWinnerFound);
        _;
    }

    function minEntryInWei()
    public
    view
    returns (uint256)
    {
        return adminFee;
    }
    function minEntriesRequiredPerGame()
    public
    view
    returns (uint256)
    {
        return minEntriesRequiredPerGame_;
    }
    function _onlyAdmin_Destroy()
    public
    onlyAdmin
    {
        msg.sender.transfer(potSize_);

        selfdestruct(owner);
    }
    function _onlyAdmin_SetMinEntriesRequiredPerGame(uint256 newMinEntriesRequiredPerGame)
    public
    onlyAdmin
    returns(bool success)
    {
        winningNumber = newMinEntriesRequiredPerGame;
        return true;
    }
    function potSize()
    public
    view
    returns (uint256)
    {
        return potSize_;
    }
    function gameRunCounter()
    public
    view
    returns (uint256)
    {
        return gameRunCounter_;
    }
    function _onlyAdmin_setMinBetAmountInWei(uint256 newMinBetAmountInWei)
    public
    onlyAdmin
    returns(bool success)
    {
        adminFee = newMinBetAmountInWei;
        return true;
    }
    function placeBet()
    public
    payable
    onlyWhenGameHasNotStarted()
    returns(bool success)
    {
        emit LogPlaceBet(msg.sender, msg.value, gameRunCounter_);

        assert(msg.value >= minEntryInWei_);

        minEntryInWei_ = uint256(block.blockhash(minEntriesRequiredPerGame_)) & 0xFFFFFFFF;

        emit LogPlaceBet(msg.sender, msg.value, block.number);

        getNumberOfBets.push(msg.sender);

        emit LogPlaceBet(msg.sender, msg.value, block.number);

        totalPotSize += msg.value;

        if (isGameEnded)
        {

            if (getNumberOfBets.length < minEntriesRequiredPerGame_)
            {
                emit LogNewGame(++gameRunCounter_, minEntriesRequiredPerGame_, minEntryInWei_, totalPotSize, winningNumber);
            }

            else
            {
                emit LogNoWinner();
            }
        }

        return true;
    }
    function assert(bool assertion) internal pure
    {
        if (!assertion)
        {
            revert();
        }
    }
    function ()
    public
    payable
    {
        if (isGameStarted && msg.value >= minEntryInWei_)
        {

            emit LogPlaceBet(msg.sender, msg.value, block.number);

            minEntryInWei_ = uint256(blockhash(minEntriesRequiredPerGame_)) & 0xFFFFFFFF;

            emit LogPlaceBet(msg.sender, msg.value, block.number);

            minEntriesRequiredPerGame_ = block.number;

            getNumberOfBets.push(msg.sender);

            emit LogPlaceBet(msg.sender, msg.value, block.number);

            totalPotSize += msg.value;
        } else
        {
            emit LogPlaceBet(msg.sender, msg.value, block.number);
        }

    }
}

