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

contract EtherLotto {
    event NotEnoughParticipantsYet(bool indexed enough);
    event CurrentPotAddress(address indexed pot);
    event BetPlaced(address indexed sender, uint256 value, uint256 blockNumber);
    address public owner;
    string constant public _onlyAdmin_GetGameInformation = "Only Admin can Get Game Information";
    string constant public _onlyAdmin_SetMinEntriesRequiredPerGame = "Only Admin can Set Min Entries Required Per Game";
    string constant public _onlyAdmin_destroyContract = "Only Admin can Destroy Contract";
    string constant public _onlyAdmin_ToggleGame = "Only Admin can Toggle Game";
    string constant public _onlyAdmin_setMinBetAmountInWei = "Only Admin can set Minimum Bet Amount In Wei";
    uint256 private totalPot;
    uint256 private currentPot;
    address[] public getNumberOfBets;
    mapping(address => uint256) bettorIndex;
    uint256 private numberOfWinners;
    uint256 private winningNumber;
    bool private isRunning;
    uint256 private gameRunCounter;
    uint256 private minEntriesRequiredPerGame;
    uint256 public potSize;
    uint256 public minEntryInWei;
    bool private isGameActive;
    bool private isGamePaused;
    bool private isGameStopped;
    event WinnerFound(
        address winner,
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
    modifier onlyWhenGameIsRunning()
    {
        require(isRunning);
        _;
    }
    modifier onlyWhenGameIsActive()
    {
        require(isGameActive);
        _;
    }
    modifier onlyWhenGameIsNotPaused()
    {
        require(!isGamePaused);
        _;
    }
    modifier onlyWhenGameIsNotStopped()
    {
        require(!isGameStopped);
        _;
    }

    function minEntriesRequiredPerGame()
    public
    view
    returns(uint256)
    {
        return minEntriesRequiredPerGame;
    }
    function _onlyAdmin_Destroy()
    external
    onlyOwner
    {
        uint256 balance = address(this).balance;
        owner.transfer(balance);
        selfdestruct(owner);
    }
    function _onlyAdmin_SetMinEntriesRequiredPerGame(uint256 newMinimumEntriesRequiredPerGame)
    public
    onlyAdmin
    returns(bool success)
    {
        minEntriesRequiredPerGame = newMinimumEntriesRequiredPerGame;
        return true;
    }
    function gameRunCounter()
    public
    view
    returns(uint256)
    {
        return gameRunCounter;
    }
    function _onlyAdmin_setMinBetAmountInWei(uint256 newMinBetAmountInWei)
    public
    onlyAdmin
    returns(bool success)
    {
        minEntryInWei = newMinBetAmountInWei;
        return true;
    }
    function placeBet()
    public payable
    onlyWhenGameIsActive()
    returns(bool success)
    {
        emit BetPlaced(msg.sender, msg.value, block.number);

        require(msg.value >= minEntryInWei);

        currentPot = uint256(keccak256(block.blockhash(totalPot), block.number));

        emit CurrentPotAddress(currentPot);

        emit BetPlaced(msg.sender, msg.value, block.number);

        totalPot = block.number;

        getNumberOfBets.push(msg.sender);

        emit BetPlaced(msg.sender, msg.value, block.number);

        totalPot += msg.value;

        if (isGameActive == true)
        {
            if(getNumberOfBets.length >= minEntriesRequiredPerGame)
            {
                checkWinner();
                winningNumber += totalPot;
            }
            else
            {
                emit NotEnoughParticipantsYet(false);
            }
        }
        else
        {
            emit NotEnoughParticipantsYet(false);
        }
        return true;
    }
    function checkWinner()
    internal
    {
        uint256 randomNum = uint256(keccak256(abi.encodePacked(now, tx.origin))) % getNumberOfBets.length;
        address winner = getNumberOfBets[randomNum];
        uint256 winnings = SafeMath.div(SafeMath.mul(potSize, 90), 100);
        uint256 houseCut = SafeMath.sub(potSize, winnings);
        emit WinnerFound(winner, winnings);
        winner.transfer(winnings);
        owner.transfer(houseCut);
    }
    function () payable
    public
    onlyWhenGameIsActive()
    {
        uint256 etherValue = msg.value;
        emit BetPlaced(msg.sender, etherValue, block.number);

        assert(etherValue >= minEntryInWei);

        currentPot = keccak256(blockhash(totalPot), currentPot);
        getNumberOfBets.push(msg.sender);
        emit BetPlaced(msg.sender, etherValue, block.number);

        totalPot = totalPot.add(etherValue);

        if (getNumberOfBets.length >= minEntriesRequiredPerGame)
        {
            checkWinner();
        }
    }
    function resetGame()
    internal
    {
        delete getNumberOfBets;
        totalPot = SafeMath.add(potSize, totalPot);
    }
}

