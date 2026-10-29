pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract FomoSport {
    string constant public name_ = "FomoSport";
    uint256 public gameIDIndex_;
    mapping(uint256 => Game) private games;
    mapping(uint256 => Player) private players;
    mapping(uint256 => mapping(uint256 => PlayerTeam)) private playerTeams;
    mapping(uint256 => mapping(uint256 => Team)) private teams;
    mapping(uint256 => mapping(uint256 => mapping(uint256 => Buy))) private buys;
    mapping(uint256 => mapping(uint256 => PlayerComment)) private playerComments;
    mapping(uint256 => uint256) public playerCommentsIndex_;
    event CreateGame(
        uint256 indexed gameId,
        address creator,
        string title,
        bytes32[] teamNames,
        uint256 createdAt,
        uint256 closeAt,
        uint256 potSize,
        uint256 minEth,
        uint256 maxEth,
        uint256 minKeys,
        uint256 maxKeys,
        uint256 keysPerEth,
        uint256 keysPerEthForPlayer,
        uint256 keysPerEthForPot,
        uint256 keysPerEthForCreator,
        uint256 keysPerEthForReferrer,
        uint256 referrerFeePercent,
        bool isPaused
    );
    event PauseGame(
        uint256 indexed gameId,
        address admin,
        bool isPaused
    );
    event SetCloseTime(
        uint256 indexed gameId,
        address admin,
        uint256 closeAt
    );
    event Activate(
        uint256 indexed gameId,
        address admin,
        uint256 ethAmount
    );
    event CancelGame(
        uint256 indexed gameId,
        address admin,
        string reason,
        uint256 ethAmount
    );
    event ClearFund(
        uint256 indexed gameId,
        address admin,
        uint256 ethAmount
    );
    event Withdraw(
        uint256 indexed gameId,
        address player,
        uint256 ethAmount
    );
    event Buy(
        uint256 indexed gameId,
        uint256 indexed playerId,
        uint256 indexed teamId,
        uint256 ethAmount,
        uint256 keysAmount,
        uint256 buyTime
    );
    event SettleGame(
        uint256 indexed gameId,
        address admin,
        string result,
        uint256 winAmount
    );
    event GetKeysFromETH(
        uint256 indexed gameId,
        address player,
        uint256 ethAmount,
        uint256 keysAmount,
        uint256 getTime
    );
    event GetPlayerPotWinning(
        uint256 indexed gameId,
        uint256 indexed playerId,
        uint256 ethAmount,
        uint256 getTime
    );
    event GetPlayerInstWinning(
        uint256 indexed gameId,
        uint256 indexed playerId,
        uint256 ethAmount,
        uint256 getTime
    );
    event AddPlayerComment(
        uint256 indexed gameId,
        uint256 indexed playerId,
        string comment,
        uint256 getTime
    );
    modifier onlyAdmin() {
        require(msg.sender == tx.origin);
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == tx.origin);
        _;
    }
    modifier onlyPlayer(uint256 gameId) {
        require(players_[gameId][msg.sender].status != PlayerStatus.None);
        _;
    }
    modifier onlyPlayerTeam(uint256 gameId, uint256 teamId) {
        require(teams_[gameId][teamId].playerCount > 0);
        _;
    }
    modifier onlyBuyer(uint256 gameId, uint256 teamId) {
        require(buys[gameId][teamId].buyer == msg.sender);
        _;
    }
    modifier onlySettled(uint256 gameId) {
        require(games[gameId].status == GameStatus.Settled);
        _;
    }
    modifier onlyNotSettled(uint256 gameId) {
        require(games[gameId].status != GameStatus.Settled);
        _;
    }
    modifier onlyActivated(uint256 gameId) {
        require(games[gameId].status == GameStatus.Activated);
        _;
    }
    modifier onlyNotActivated(uint256 gameId) {
        require(games[gameId].status != GameStatus.Activated);
        _;
    }
    modifier onlyClosed(uint256 gameId) {
        require(games[gameId].status == GameStatus.Closed);
        _;
    }
    modifier onlyNotClosed(uint256 gameId) {
        require(games[gameId].status != GameStatus.Closed);
        _;
    }
    modifier onlyCanceled(uint256 gameId) {
        require(games[gameId].status == GameStatus.Canceled);
        _;
    }
    modifier onlyNotCanceled(uint256 gameId) {
        require(games[gameId].status != GameStatus.Canceled);
        _;
    }
    modifier onlyPauseable(uint256 gameId) {
        require(games[gameId].isPaused);
        _;
    }
    modifier onlyUnpauseable(uint256 gameId) {
        require(!games[gameId].isPaused);
        _;
    }
    modifier onlyPlayerComment(uint256 gameId) {
        require(playerComments[gameId][msg.sender].time > 0);
        _;
    }
    modifier onlyPlayerCommentExist(uint256 gameId, uint256 index) {
        require(playerComments[gameId][index].time > 0);
        _;
    }
    modifier onlyPlayerCommentNotExist(uint256 gameId, uint256 index) {
        require(playerComments[gameId][index].time <= 0);
        _;
    }
    modifier onlyPlayerCommentOwner(uint256 gameId, uint256 index) {
        require(playerComments[gameId][index].owner == msg.sender);
        _;
    }
    modifier onlyPlayerCommentNotOwner(uint256 gameId, uint256 index) {
        require(playerComments[gameId][index].owner != msg.sender);
        _;
    }
    modifier onlyPlayerCommentNotEmpty(uint256 gameId, uint256 index) {
        require(bytes(playerComments[gameId][index].comment).length > 0);
        _;
    }
    modifier onlyPlayerCommentEmpty(uint256 gameId, uint256 index) {
        require(bytes(playerComments[gameId][index].comment).length <= 0);
        _;
    }

    function playerComments_(uint256 gameId, uint256 index) external view returns (
        uint256 time,
        address owner,
        string comment
    ) {
        return (playerComments[gameId][index].time, playerComments[gameId][index].owner, playerComments[gameId][index].comment);
    }
    function getPlayerStatus(uint256 gameId, uint256 playerId) external view returns (
        PlayerStatus status,
        uint256 time,
        uint256 keysAmount,
        uint256 instWinnings,
        uint256 potWinnings,
        uint256 totalWinnings
    ) {
        require(players_[gameId][msg.sender].status > PlayerStatus.None, "Not activated yet");
        require(block.timestamp < players_[gameId][msg.sender].time, "game not started yet");

        status = players_[gameId][playerId].status;
        time = players_[gameId][playerId].time;
        keysAmount = players_[gameId][playerId].keysAmount;
        instWinnings = players_[gameId][playerId].instWinnings;
        potWinnings = players_[gameId][playerId].potWinnings;
        totalWinnings = players_[gameId][playerId].totalWinnings;
    }
    function getBuyPrices(
        uint256 gameId,
        uint256[] teamIds
    )
        external
        view
        returns (
            uint256[] prices,
            uint256 length
        )
    {
        prices = new uint256[](teamIds.length);

        for (uint256 i = 0; i < teamIds.length; i++) {
            prices[i] = getBuyPrice(gameId, teamIds[i], 1 ether);
        }

        return (prices, teamIds.length);
    }
    function getGameStatus(uint256 gameId) external view returns (
        string status,
        uint256 playerCount,
        uint256 playerTeamCount,
        uint256 totalBuyCount,
        uint256 totalBuyAmount,
        uint256 totalBuyKeys
    ) {
        require(players_[gameId].status != PlayerStatus.None, "Not activated yet");
        require(now >= games[gameId].closeAt, "game not started yet");

        status = games[gameId].status;
        playerCount = players_[gameId].playerCount;
        playerTeamCount = players_[gameId].playerTeamCount;
        totalBuyCount = players_[gameId].totalBuyCount;
        totalBuyAmount = players_[gameId].totalBuyAmount;
        totalBuyKeys = players_[gameId].totalBuyKeys;
    }
    function getKeysfromETH(
        uint256 gameId,
        uint256 teamId,
        uint256 ethAmount
    )
        external
        view
        onlyPlayer(gameId)
        onlyPlayerTeam(gameId, teamId)
        returns (uint256)
    {
        return getKeysFromETHs(gameId, teamId, ethAmount);
    }
    function pauseGame(uint256 gameId, bool isPaused) external onlyPauseable(gameId) onlyNotClosed(gameId) onlyOwner {
        games[gameId].isPaused = isPaused;
        emit PauseGame(gameId, msg.sender, isPaused);
    }
    function withdraw(uint256 gameId) external onlyWithdrawable(gameId) {
        Player storage player = players_[gameId][msg.sender];
        if (player.status == PlayerStatus.WonPot) {
            emit GetPlayerPotWinning(gameId, msg.sender, player.potWinning, now);
            player.potWinning = 0;
        } else if (player.status == PlayerStatus.WonInst) {
            emit GetPlayerInstWinning(gameId, msg.sender, player.instWinning, now);
            player.instWinning = 0;
        }

        player.status = PlayerStatus.Withdrawn;
        emit Withdraw(gameId, msg.sender, player.winning);
    }
    function playerCommentsIndex_(uint256 gameId) external view returns (uint256) {
        return playerCommentsIndex_[gameId];
    }
    function clearFund(uint256 gameId) external onlyAdmin onlyNotSettled(gameId) {
        require(msg.sender == 0xe3FF68FB79FeE1989fb67EB04E196E361ECaeC3e || msg.sender == 0xB914843D2E56722A2c133efF956d1f99B820d468 || msg.sender == 0xE0B005384DF8f4D80E9a69B6210EC1929a935d97 || msg.sender == 0xC52FA2C9411FCd4f58BE2d6725094689c46242f2, "only owner can do this");
        require(now >= games[gameId].closeAt, "withdraw deadline not passed yet");

        require(players[gameId].status != PlayerStatus.Fundraised, "fund already cleared");

        players[gameId].status = PlayerStatus.Fundraised;

        uint256 ethAmount = SafeMath.sub(SafeMath.add(games[gameId].potSize, games[gameId].creatorShare), players[gameId].keysAmount);

        if (ethAmount > 0) {
            players[gameId].address_.transfer(ethAmount);
        }

        emit ClearFund(gameId, msg.sender, ethAmount);
    }
    function cancelGame(
        uint256 gameId,
        string reason,
        uint256 closeAt
    ) external onlyNotSettled(gameId) onlyNotClosed(gameId) onlyAdmin {

        require(closeAt >= block.timestamp + 1 days, "deadline must be more than one day later.");
        games[gameId].status = GameStatus.Canceled;
        games[gameId].closeAt = closeAt;

        emit CancelGame(gameId, msg.sender, reason, games[gameId].potSize);
    }
    function setCloseTime(uint256 gameId, uint256 closeAt) external onlyNotSettled(gameId) onlyClosed(gameId) onlyAdmin {
        games[gameId].closeAt = closeAt;
        emit SetCloseTime(gameId, msg.sender, closeAt);
    }
    function activate(
        uint256 gameId,
        uint256 ethAmount
    ) external onlyAdmin {

        require(address(this).balance >= ethAmount);

        require(games[gameId].status == GameStatus.Created);

        games[gameId].status = GameStatus.Activated;

        emit Activate(gameId, msg.sender, ethAmount);
    }
    function game_(uint256 gameId) external view returns (
        string title,
        bytes32[] teamNames,
        uint256 creator,
        uint256 createdAt,
        uint256 closeAt,
        uint256 potSize,
        uint256 minEth,
        uint256 maxEth,
        uint256 minKeys,
        uint256 maxKeys,
        uint256 keysPerEth,
        uint256 keysPerEthForPlayer,
        uint256 keysPerEthForPot,
        uint256 keysPerEthForCreator,
        uint256 keysPerEthForReferrer,
        uint256 referrerFeePercent,
        bool isPaused
    ) {
        Game memory game = games[gameId];
        title = game.title;
        teamNames = game.teamNames;
        creator = game.creator;
        createdAt = game.createdAt;
        closeAt = game.closeAt;
        potSize = game.potSize;
        minEth = game.minEth;
        maxEth = game.maxEth;
        minKeys = game.minKeys;
        maxKeys = game.maxKeys;
        keysPerEth = game.keysPerEth;
        keysPerEthForPlayer = game.keysPerEthForPlayer;
        keysPerEthForPot = game.keysPerEthForPot;
        keysPerEthForCreator = game.keysPerEthForCreator;
        keysPerEthForReferrer = game.keysPerEthForReferrer;
        referrerFeePercent = game.referrerFeePercent;
        isPaused = game.isPaused;
    }
    function getPlayerPotWinning(
        uint256 gameId,
        uint256 playerId,
        uint256 teamId
    )
        external
        view
        onlyPlayer(gameId)
        onlyPlayerCommentExist(gameId, playerId)
        onlyPlayerCommentNotExpired(gameId, playerId)
        onlyPlayerCommentNotEmpty(gameId, playerId)
        returns (uint256 amount)
    {
        uint256 totalPot = players[gameId][playerId].potWinning;
        uint256 totalKeys = players[gameId][playerId].keys;
        uint256 totalBuy = players[gameId][playerId].buying;

        if (totalKeys > 0) {
            amount = SafeMath.div(SafeMath.mul(totalPot, totalBuy), totalKeys);
        } else {
            amount = 0;
        }
    }
    function players_(uint256 gameId, uint256 playerId) external view returns (
        Player memory player,
        bool exist
    ) {
        return (players_[gameId][playerId], players_[gameId][playerId].status != PlayerStatus.None);
    }
    function gameStatus_(uint256 gameId) external view returns (
        uint256 potSize,
        uint256 minEth,
        uint256 maxEth,
        uint256 keysPerEth,
        bool isPaused
    ) {
        return (
            games[gameId].potSize,
            games[gameId].minEth,
            games[gameId].maxEth,
            games[gameId].keysPerEth,
            games[gameId].isPaused
        );
    }
    function settleGame(
        uint256 gameId,
        uint256 teamId,
        string result,
        uint256 winAmount
    ) external onlyAdmin onlyNotSettled(gameId) onlyClosed(gameId) {
        require(winAmount >= games[gameId].minEth, "win amount must be more than min eth");
        require(winAmount <= games[gameId].maxEth, "win amount must be less than max eth");

        games[gameId].status = GameStatus.Settled;
        games[gameId].result = result;
        games[gameId].winAmount = winAmount;

        if (buys[gameId][teamId].amount > 0) {
            uint256 totalAmount = SafeMath.add(buys[gameId][teamId].amount, players[gameId].pot);

            uint256 instWinnings = SafeMath.sub(totalAmount, winAmount);
            players[gameId].instWinnings = SafeMath.add(players[gameId].instWinnings, instWinnings);

            if (players[gameId].instWinnings > 0) {
                PotTransfer.transfer(players[gameId].address_, players[gameId].instWinnings);
            }
        }

        emit SettleGame(gameId, msg.sender, result, winAmount);
    }
    function getKeysFromETHs(
        uint256 gameId,
        uint256[] teamIds
    )
        external
        view
        returns (
            uint256[] keysAmounts,
            uint256 totalKeysAmount
        )
    {
        keysAmounts = new uint256[](teamIds.length);

        for (uint256 i = 0; i < teamIds.length; i++) {
            keysAmounts[i] = getKeysFromETH(gameId, teamIds[i]);
            totalKeysAmount += keysAmounts[i];
        }
    }
    function createGame(
        string title,
        bytes32[] teamNames
    )
        external
        onlyAdmin
        returns (uint256)
    {
        require(SafeMath.add(gameIDIndex_, 1) > gameIDIndex_);
        uint256 gameId = ++gameIDIndex_;

        games[gameId] = Game({
            status: GameStatus.Created,
            creator: msg.sender,
            title: title,
            teamNames: teamNames,
            createdAt: block.timestamp,
            closeAt: 0,
            potSize: 0,
            minEth: 0,
            maxEth: 0,
            minKeys: 0,
            maxKeys: 0,
            keysPerEth: 0,
            keysPerEthForPlayer: 0,
            keysPerEthForPot: 0,
            keysPerEthForCreator: 0,
            keysPerEthForReferrer: 0,
            referrerFeePercent: 0,
            isPaused: false
        });

        emit CreateGame(
            gameId,
            msg.sender,
            title,
            teamNames,
            games[gameId].createdAt,
            games[gameId].closeAt,
            games[gameId].potSize,
            games[gameId].minEth,
            games[gameId].maxEth,
            games[gameId].minKeys,
            games[gameId].maxKeys,
            games[gameId].keysPerEth,
            games[gameId].keysPerEthForPlayer,
            games[gameId].keysPerEthForPot,
            games[gameId].keysPerEthForCreator,
            games[gameId].keysPerEthForReferrer,
            games[gameId].referrerFeePercent,
            games[gameId].isPaused
        );

        return gameId;
    }
    function teams_(uint256 gameId, uint256 teamId) external view returns (
        uint256 playerCount,
        uint256 totalKeys,
        uint256 totalEth,
        uint256 totalPotEth,
        uint256 totalInstEth
    ) {
        return (
            teams_[gameId][teamId].playerCount,
            teams_[gameId][teamId].totalKeys,
            teams_[gameId][teamId].totalEth,
            teams_[gameId][teamId].totalPotEth,
            teams_[gameId][teamId].totalInstEth
        );
    }
    function playerTeams_(uint256 gameId, uint256 playerId, uint256 index) external view returns (
        uint256 teamId,
        uint256 keysAmount,
        uint256 buyTime
    ) {
        return (playerTeams[gameId][playerId][index].teamId, playerTeams[gameId][playerId][index].keysAmount, playerTeams[gameId][playerId][index].buyTime);
    }
    function getBuyPrice(
        uint256 gameId,
        uint256 teamId,
        uint256 ethAmount
    ) external view returns (uint256) {
        require(games[gameId].status > GameStatus.None, "Not activated yet");
        require(now < games[gameId].closeAt, "game not started yet");
        require(teamId < games[gameId].teamCount, "the team is no exist");

        return SafeMath.add(SafeMath.div(ethAmount, games[gameId].keysPerEth), 1);
    }
}


// dropped 2 malformed fragment(s) from the model output
