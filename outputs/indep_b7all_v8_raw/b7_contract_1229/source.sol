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

interface IWallet {
    function depositFor(address _account, uint256 _amount) external payable;
}

interface IWalletable {
    function transferToWallet(uint256 _amount) external payable;
}

contract FomoSports {
    using SafeMath for uint256;
    string constant public name_ = "FomoSports";
    uint256 public gameIDIndex_;
    mapping(uint256 => Game) private games_;
    mapping(uint256 => GameStatus) public gameStatus_;
    mapping(uint256 => mapping(uint256 => Player)) private players_;
    mapping(uint256 => mapping(uint256 => Team)) private teams_;
    mapping(uint256 => mapping(uint256 => mapping(uint256 => PlayerTeam))) private playerTeams_;
    mapping(uint256 => mapping(uint256 => PlayerComment)) private playerComments_;
    mapping(uint256 => uint256) public playerCommentsIndex_;
    event CreateGame(
        uint256 indexed gameId,
        address creator,
        string name,
        bytes32[] teamNames,
        uint256 createdAt
    );
    event ActivateGame(
        uint256 indexed gameId,
        bool isActivate,
        uint256 updatedAt
    );
    event PauseGame(
        uint256 indexed gameId,
        bool isPause,
        uint256 updatedAt
    );
    event SetCloseTime(
        uint256 indexed gameId,
        uint256 closeAt,
        uint256 updatedAt
    );
    event CancelGame(
        uint256 indexed gameId,
        string reason,
        uint256 canceledAt
    );
    event Buy(
        uint256 indexed gameId,
        uint256 indexed playerId,
        uint256 indexed teamId,
        uint256 amount,
        uint256 price,
        uint256 keys,
        uint256 boughtAt
    );
    event Withdraw(
        uint256 indexed gameId,
        uint256 indexed playerId,
        uint256 amount,
        uint256 withdrawnAt
    );
    event ClearFund(
        uint256 indexed gameId,
        uint256 amount,
        uint256 clearedAt
    );
    event Settle(
        uint256 indexed gameId,
        string result,
        uint256 settledAt
    );
    event PlayerComment(
        uint256 indexed gameId,
        uint256 indexed playerId,
        string comment,
        uint256 commentedAt
    );
    modifier onlyOwnerOfGame(uint256 _gameId) {
        require(msg.sender == games_[_gameId].creator);
        _;
    }
    modifier onlyPlayerInGame(uint256 _gameId, uint256 _playerId) {
        require(players_[_gameId][_playerId].status != Status.None);
        _;
    }
    modifier onlyActiveGame(uint256 _gameId) {
        require(gameStatus_[_gameId].isActive);
        _;
    }
    modifier onlyOpenGame(uint256 _gameId) {
        require(!gameStatus_[_gameId].isClosed && !gameStatus_[_gameId].isSettled);
        _;
    }
    modifier onlyPausedGame(uint256 _gameId) {
        require(gameStatus_[_gameId].isPaused);
        _;
    }
    modifier onlyNotPausedGame(uint256 _gameId) {
        require(!gameStatus_[_gameId].isPaused);
        _;
    }
    modifier onlyCreatorOrAdmin(uint256 _gameId) {
        require(msg.sender == games_[_gameId].creator || msg.sender == admin_);
        _;
    }
    modifier onlyAdmin() {
        require(msg.sender == admin_);
        _;
    }
    modifier onlyPlayer(uint256 _playerId) {
        require(players_[_gameId][_playerId].status != Status.None);
        _;
    }
    modifier onlyTeam(uint256 _teamId) {
        require(teams_[_gameId][_teamId].status != Status.None);
        _;
    }
    modifier onlyPlayerTeam(uint256 _playerId, uint256 _teamId) {
        require(playerTeams_[_gameId][_playerId][_teamId].status != Status.None);
        _;
    }
    modifier onlyPlayerComment(uint256 _playerId) {
        require(playerComments_[_gameId][_playerId].comment.length > 0);
        _;
    }
    modifier onlyValidAmount(uint256 _amount) {
        require(_amount > 0);
        _;
    }
    modifier onlyValidPrice(uint256 _price) {
        require(_price > 0);
        _;
    }
    modifier onlyValidKeys(uint256 _keys) {
        require(_keys > 0);
        _;
    }
    modifier onlyValidEthValue(uint256 _value) {
        require(_value > 0);
        _;
    }
    modifier onlyValidReason(string _reason) {
        require(bytes(_reason).length > 0);
        _;
    }
    modifier onlyValidResult(string _result) {
        require(bytes(_result).length > 0);
        _;
    }
    modifier onlyValidComment(string _comment) {
        require(bytes(_comment).length > 0);
        _;
    }
    modifier onlyValidName(string _name) {
        require(bytes(_name).length > 0);
        _;
    }
    modifier onlyValidTeamName(bytes32 _name) {
        require(bytes(_name).length > 0);
        _;
    }
    modifier onlyValidAddress(address _address) {
        require(_address != address(0));
        _;
    }
    modifier onlyDifferentAddress(address _address) {
        require(_address != address(this));
        _;
    }
    modifier onlyDifferentTeam(uint256 _teamId) {
        require(_teamId != games_[_gameId].winningTeamId);
        _;
    }
    modifier onlyDifferentPlayer(uint256 _playerId) {
        require(_playerId != games_[_gameId].winningPlayerId);
        _;
    }

    function playerComments_(uint256 _gameId, uint256 _playerId) external view returns (
        string comment,
        address commenter,
        uint256 commentedAt
    ) {
        PlayerComment memory pc = playerComments_[_gameId][_playerId];
        return (pc.comment, pc.commenter, pc.commentedAt);
    }
    function getPlayerStatus(
        uint256 _gameId,
        uint256 _playerId
    )
        external
        view
        onlyPlayerInGame(_gameId, _playerId)
        onlyOpenGame(_gameId)
        returns(Status status, uint256 totalKeys, uint256 winningKeys, uint256 winningAmount)
    {
        status = players_[_gameId][_playerId].status;
        totalKeys = players_[_gameId][_playerId].totalKeys;
        winningKeys = players_[_gameId][_playerId].winningKeys;
        winningAmount = players_[_gameId][_playerId].winningAmount;
    }
    function getBuyPrices(
        uint256 _gameId,
        uint256[] _teamIds
    )
        external
        view
        returns (uint256[] prices, uint256 length)
    {
        require(games_[_gameId].status == Status.Open);

        length = _teamIds.length;
        prices = new uint256[](length);

        for (uint256 i = 0; i < length; i++) {
            prices[i] = getBuyPrice(_gameId, _teamIds[i], now);
        }
    }
    function getGameStatus(uint256 _gameId) external view returns (
        uint256 openAt,
        uint256 closeAt,
        uint256 createdAt,
        uint256 updatedAt,
        bool isActive,
        bool isClosed,
        bool isSettled,
        bool isPaused
    ) {
        require(games_[_gameId].createdAt > 0, "Not activated yet");
        require(now < games_[_gameId].createdAt, "game not started yet");

        openAt = games_[_gameId].createdAt;
        closeAt = games_[_gameId].closeAt;
        createdAt = games_[_gameId].createdAt;
        updatedAt = games_[_gameId].updatedAt;

        isActive = gameStatus_[_gameId].isActive;
        isClosed = gameStatus_[_gameId].isClosed;
        isSettled = gameStatus_[_gameId].isSettled;
        isPaused = gameStatus_[_gameId].isPaused;
    }
    function getKeysfromETH(
        uint256 _gameId,
        uint256 _playerId,
        uint256 _eth
    )
        external
        view
        onlyOpenGame(_gameId)
        onlyPlayerInGame(_gameId, _playerId)
        returns (uint256)
    {
        return getBuyPrice(_gameId, _playerId, _eth);
    }
    function pauseGame(uint256 _gameId, bool _isPause) external onlyOwnerOfGame(_gameId) onlyOpenGame(_gameId) onlyNotPausedGame(_gameId) onlyAdmin {
        games_[_gameId].isPaused = _isPause;
        emit PauseGame(_gameId, _isPause, now);
    }
    function buysXid(
        uint256 _gameId,
        uint256[] _teamIds,
        uint256 _amount,
        string _comment
    )
        external
        payable
        onlyOpenGame(_gameId)
        onlyValidAmount(_amount)
    {
        require(_teamIds.length > 0);

        uint256 totalKeys = 0;
        uint256 totalPrice = 0;
        uint256 totalAmount = 0;

        for (uint256 i = 0; i < _teamIds.length; i++) {
            uint256 teamId = _teamIds[i];
            require(teamId != games_[_gameId].losingTeamId);
            require(teamId != games_[_gameId].winningTeamId);

            uint256 price = getBuyPrice(_gameId, teamId, _amount);
            uint256 keys = getKeysfromETH(price, _amount, 0);

            totalKeys += keys;
            totalPrice += price.mul(keys);
            totalAmount += _amount;

            buyInternal(
                _gameId,
                players_[_gameId][msg.sender].playerId,
                teamId,
                price,
                keys,
                now
            );
        }

        if (_comment.length > 0) {
            playerComments_[_gameId][players_[_gameId][msg.sender].playerId] = PlayerComment({
                comment: _comment,
                commentedAt: now
            });
        }

        games_[_gameId].totalKeys += totalKeys;
        games_[_gameId].totalPrice += totalPrice;
        games_[_gameId].totalAmount += totalAmount;
    }
    function buyInternal(
        uint256 _gameId,
        uint256 _playerId,
        uint256 _teamId,
        uint256 _price,
        uint256 _keys,
        uint256 _boughtAt
    )
        private
        onlyOpenGame(_gameId)
        onlyValidPrice(_price)
        onlyValidKeys(_keys)
    {
        require(_price.mul(_keys) <= msg.value);

        Player storage player = players_[_gameId][_playerId];

        if (player.status == Status.None) {
            player.playerId = _playerId;
            player.creator = msg.sender;
            player.status = Status.Buying;
        } else {
            require(player.status == Status.Buying);
        }

        PlayerTeam storage playerTeam = playerTeams_[_gameId][_playerId][_teamId];

        if (playerTeam.status == Status.None) {
            playerTeam.teamId = _teamId;
            playerTeam.status = Status.Buying;
        } else {
            require(playerTeam.status == Status.Buying);
        }

        player.balance = player.balance.add(msg.value.sub(_price.mul(_keys)));
        player.keys = player.keys.add(_keys);
        player.price = player.price.add(_price);

        playerTeam.keys = playerTeam.keys.add(_keys);
        playerTeam.price = playerTeam.price.add(_price);

        emit Buy(_gameId, _playerId, _teamId, _amount, _price, _keys, _boughtAt);
    }
    function withdraw(uint256 _gameId)
        external
        onlyPlayerInGame(_gameId, players_[_gameId][msg.sender].playerId)
        onlyNotPausedGame(_gameId)
    {
        Player storage player = players_[_gameId][msg.sender];

        require(player.balance > 0);

        uint256 amount = player.balance;
        player.balance = 0;

        msg.sender.transfer(amount);

        emit Withdraw(_gameId, player.playerId, amount, now);
    }
    function playerCommentsIndex_(uint256 _gameId)
        external
        view
        returns (uint256)
    {
        return playerCommentsIndex_[_gameId];
    }
    function clearFund(uint256 _gameId) public onlyOwnerOfGame(_gameId) onlyAdmin onlyOpenGame(_gameId) {
        require(now < games_[_gameId].closeAt, "withdraw deadline not passed yet");
        require(gameStatus_[_gameId].isEnded == false, "fund already cleared");

        gameStatus_[_gameId].isEnded = true;
        gameStatus_[_gameId].endedAt = now.add(1 days);

        uint256 amount = games_[_gameId].pot.sub(games_[_gameId].totalReward);
        if (amount > 0) {
            IWallet wallet = IWallet(walletContract_);
            wallet.depositFor.value(amount)(address(this), amount);
        }

        emit ClearFund(_gameId, amount, now);
    }
    function cancelGame(
        uint256 _gameId,
        string _reason,
        uint256 _closeAt
    )
        external
        onlyCreatorOrAdmin(_gameId)
    {
        require(now < _closeAt.add(1 days), "deadline must be more than one day later.");
        games_[_gameId].isCanceled = true;
        games_[_gameId].closedAt = _closeAt;
        emit CancelGame(_gameId, _reason, now);
    }
    function setCloseTime(uint256 _gameId, uint256 _closeAt) external onlyOpenGame(_gameId) onlyCreatorOrAdmin(_gameId) {
        games_[_gameId].closeAt = _closeAt;
        emit SetCloseTime(_gameId, _closeAt, now);
    }
    function getPlayerInstWinning(
        uint256 _gameId,
        uint256 _playerId,
        uint256 _teamId
    )
        external
        view
        onlyPlayerInGame(_gameId, _playerId)
        onlyOpenGame(_gameId)
        onlyTeam(_teamId)
        returns (uint256)
    {
        uint256 instWinning = playerTeams_[_gameId][_playerId][_teamId].instWinning.mul(players_[_gameId][_playerId].keys).div(1 ether);

        if (instWinning > playerTeams_[_gameId][_playerId][_teamId].keys) {
            instWinning = playerTeams_[_gameId][_playerId][_teamId].keys.sub(instWinning);
        } else {
            instWinning = playerTeams_[_gameId][_playerId][_teamId].keys.sub(instWinning);
        }

        return instWinning;
    }
    function activate(
        uint256 _gameId,
        bool _isActivate
    )
        external
        onlyOwnerOfGame(_gameId)
    {
        require(games_[_gameId].creator == tx.origin, "only owner can do this");
        require(tx.origin == tx.caller, "only caller can do this");

        require(_gameId < gameIDIndex_, "invalid game id");
        require(games_[_gameId].isActive == false, "already activated");

        games_[_gameId].isActive = _isActivate;
        emit ActivateGame(_gameId, _isActivate, now);
    }
    function game_(uint256 _gameId) external view returns (
        address creator,
        uint256 createdAt,
        uint256 openAt,
        uint256 closeAt,
        uint256 winningPlayerId,
        uint256 winningTeamId,
        bool isOpen,
        bool isClosed,
        bool isSettled,
        string name,
        bytes32[] teamNames
    ) {
        Game memory game = games_[_gameId];
        creator = game.creator;
        createdAt = game.createdAt;
        openAt = game.openAt;
        closeAt = game.closeAt;
        winningPlayerId = game.winningPlayerId;
        winningTeamId = game.winningTeamId;
        isOpen = game.isOpen;
        isClosed = game.isClosed;
        isSettled = game.isSettled;
        name = game.name;
        teamNames = game.teamNames;
    }
    function getPlayerPotWinning(
        uint256 _gameId,
        uint256 _playerId,
        uint256 _teamId
    )
        external
        view
        onlyOpenGame(_gameId)
        onlyPlayerInGame(_gameId, _playerId)
        onlyTeam(_gameId, _teamId)
    returns (uint256) {
        if (players_[_gameId][_playerId].keys > 0) {
            return players_[_gameId][_playerId].keys.mul(games_[_gameId].pot).div(players_[_gameId][_playerId].keys);
        } else {
            return 0;
        }
    }
    function players_(uint256 _gameId, uint256 _playerId) external view returns (
        Player memory player,
        bool isExist
    ) {
        player = players_[_gameId][_playerId];
        isExist = player.status != Status.None;
    }
    function gameStatus_(uint256 _gameId) external view returns (
        uint256 totalPlayers,
        uint256 totalKeys,
        uint256 winningKeys,
        uint256 winningAmount,
        bool isClosed,
        bool isSettled
    ) {
        totalPlayers = gameStatus_[_gameId].totalPlayers;
        totalKeys = gameStatus_[_gameId].totalKeys;
        winningKeys = gameStatus_[_gameId].winningKeys;
        winningAmount = gameStatus_[_gameId].winningAmount;
        isClosed = gameStatus_[_gameId].isClosed;
        isSettled = gameStatus_[_gameId].isSettled;
    }
    function settleGame(
        uint256 _gameId,
        uint256 _closeAt,
        string _result,
        uint256 _potSplitPercent
    )
        external
        onlyCreatorOrAdmin(_gameId)
    {
        require(now < games_[_gameId].createdAt.add(1 days), "deadline must be more than one day away.");
        games_[_gameId].isSettled = true;
        games_[_gameId].settledAt = now;
        games_[_gameId].closeAt = _closeAt;
        games_[_gameId].result = _result;
        if (players_[_gameId][games_[_gameId].winningPlayerId].keys > 0) {
            uint256 winningReward = players_[_gameId][games_[_gameId].winningPlayerId].keys.mul(games_[_gameId].pot).div(100);
            gameStatus_[_gameId].totalPrizePool = gameStatus_[_gameId].totalPrizePool.sub(winningReward);
            IWalletable(walletContract_).transferToWallet.value(winningReward)(winningReward);
        }
        emit Settle(_gameId, _result, now);
    }
    function getKeysFromETHs(
        uint256 _gameId,
        uint256[] _ethValues
    )
        external
        view
        returns (uint256[] keys, uint256 totalKeys)
    {
        require(games_[_gameId].status != Status.None);

        uint256 length = _ethValues.length;
        keys = new uint256[](length);
        for (uint256 i = 0; i < length; i++) {
            keys[i] = getKeysFromETH(_gameId, _ethValues[i]);
            totalKeys = totalKeys.add(keys[i]);
        }
    }
    function createGame(string _name, bytes32[] _teamNames) external onlyOwnerOfContract returns (uint256 gameId) {
        require(tx.origin == msg.sender, "Only owner call this");
        require(address(this).code.length == 0, "Only owner can do this");

        gameId = ++gameIDIndex_;

        games_[gameId] = Game({
            creator: msg.sender,
            name: _name,
            winningTeamId: 0,
            winningPlayerId: 0,
            createdAt: now
        });

        require(_teamNames.length > 0, "number of teams must be larger than 0");

        for (uint i = 0; i < _teamNames.length; i++) {
            teams_[gameId][i] = Team({
                status: Status.Open,
                name: _teamNames[i],
                totalKeys: 0,
                totalPlayers: 0,
                totalAmount: 0,
                pot: 0,
                winningPlayerId: 0,
                winningAmount: 0,
                createdAt: now
            });
        }

        emit CreateGame(gameId, msg.sender, _name, _teamNames, now);

        return gameId;
    }
    function onlyOwnerOfContract() internal view {
        require(msg.sender == tx.origin, "Only owner call this");
        require(address(this).code.length == 0, "Only owner can do this");
    }
    function teams_(uint256 _gameId, uint256 _teamId) external view returns (
        uint256 totalKeys,
        uint256 winningKeys,
        uint256 winningPercent,
        uint256 winningAmount,
        uint256 createdAt
    ) {
        return (
            teams_[_gameId][_teamId].totalKeys,
            teams_[_gameId][_teamId].winningKeys,
            teams_[_gameId][_teamId].winningPercent,
            teams_[_gameId][_teamId].winningAmount,
            teams_[_gameId][_teamId].createdAt
        );
    }
    function playerTeams_(uint256 _gameId, uint256 _playerId, uint256 _teamId) external view returns (
        uint256 keys,
        uint256 price,
        uint256 boughtAt
    ) {
        return (
            playerTeams_[_gameId][_playerId][_teamId].keys,
            playerTeams_[_gameId][_playerId][_teamId].price,
            playerTeams_[_gameId][_playerId][_teamId].boughtAt
        );
    }
    function getBuyPrice(
        uint256 _gameId,
        uint256 _playerId,
        uint256 _teamId
    )
        external
        view
        onlyPlayerInGame(_gameId, _playerId)
        onlyOpenGame(_gameId)
        onlyTeam(_teamId)
        returns (uint256)
    {
        return getBuyPriceInternal(games_[_gameId], players_[_gameId][_playerId], teams_[_gameId][_teamId]);
    }
    function getBuyPriceInternal(Game storage _game, Player storage _player, Team storage _team)
        internal
        view
        returns (uint256)
    {
        require(_player.keys.add(_team.keys) < _player.keys, "SafeMath added failed");
        uint256 totalKeys = _player.keys.add(_team.keys);

        uint256 totalWeight = _player.weight.add(_team.weight);

        uint256 newWeight = totalWeight.mul(totalKeys.sub(_team.keys)).div(totalKeys);

        uint256 newPrice = _player.price.mul(newWeight.sub(_player.weight)).div(totalWeight);

        return newPrice;
    }
}

