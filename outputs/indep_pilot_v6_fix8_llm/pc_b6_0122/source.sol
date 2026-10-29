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

interface IPlunder3dVault {
    function withdrawAll() external;
    function depositAll() external;
}

interface IBuyer {
    function buySnip3dVault(address _player) external payable;
    function buySlaughter3dBridge(address _player) external payable;
    function buyButcher(address _player) external payable;
    function buySoldier(address _player) external payable;
    function buyPlincGiverOfEth(address _player) external payable;
    function buyDirector(address _player) external payable;
    function buyCEO(address _player) external payable;
}

contract PoDDivsInterface {
    function updateEarningsPerShare(uint _ethAdded) external;
    function payDivs(address _customerAddress) external returns(uint);
}

interface IPlunder3DBridge {
    function bridgeFromPlunder3DToPLiNC(uint256 _amount) external;
}

interface IERC20 {
    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface P3DInterface {
    function buy(address) external payable returns (uint256);
    function sell(uint256) external;
    function reinvest() external;
    function withdraw() external;
    function myTokens() external view returns (uint256);
    function myDividends(bool _includeReferralBonus) external view returns (uint256);
}

contract ProofOfDecentralization {
    using SafeMath for uint256;
    address[] public management;
    uint256 constant private MANAGEMENT_FEE = 10;
    uint256 constant private MANAGEMENT_FEE_RISKY = 20;
    uint256 constant private MANAGEMENT_FEE_ARBITRAGE = 10;
    uint256 constant private MANAGEMENT_FEE_BADODDS = 10;
    uint256 constant private MANAGEMENT_FEE_CHEATLINE = 10;
    uint256 constant private MANAGEMENT_FEE_P3D = 10;
    uint256 constant private MANAGEMENT_FEE_DICE_ROLLS = 10;
    uint256 constant private MANAGEMENT_FEE_ETH_ROLLS = 10;
    uint256 constant private MANAGEMENT_FEE_POIO = 10;
    uint256 constant private MANAGEMENT_FEE_RANDOM_DISTR = 10;
    uint256 constant private MANAGEMENT_FEE_SLAUGHTER3D_BRIDGE = 10;
    uint256 constant private MANAGEMENT_FEE_SNIP3D_VAULT = 10;
    uint256 constant private MANAGEMENT_FEE_BUTCHER = 10;
    uint256 constant private MANAGEMENT_FEE_SOLDIER = 10;
    uint256 constant private MANAGEMENT_FEE_PLINC_GIVER_OF_ETH = 10;
    uint256 constant private MANAGEMENT_FEE_BUY_DIRECTOR = 10;
    uint256 constant private MANAGEMENT_FEE_BUY_CE0 = 10;
    uint256 constant private MANAGEMENT_FEE_FILL_BONDS = 10;
    uint256 constant private MANAGEMENT_FEE_FREELANCE_REINVEST = 10;
    uint256 constant private MANAGEMENT_FEE_HELP_UNSTUCK_ETHER = 10;
    uint256 constant private MANAGEMENT_FEE_TRANSFER_ETHER_TO_HELPER = 10;
    uint256 constant private MANAGEMENT_FEE_BUY_BONDS = 10;
    uint256 constant private MANAGEMENT_FEE_FORCE_BONDS = 10;
    uint256 constant private MANAGEMENT_FEE_HARVESTABLE_DIVS = 10;
    uint256 constant private MANAGEMENT_FEE_RELEASE_DIPPED = 10;
    uint256 constant private MANAGEMENT_FEE_RELEASE_LARGE = 10;
    uint256 constant private MANAGEMENT_FEE_RELEASE_MEDIUM = 10;
    uint256 constant private MANAGEMENT_FEE_RELEASE_SMALL = 10;
    uint256 constant private MANAGEMENT_FEE_SELL_BONDS = 10;
    uint256 constant private MANAGEMENT_FEE_SELL_SHARES = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_ETHER = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_BONDS = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_SHARES = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALL = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALWAYS = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_WHALE = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALL_WHALE = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALWAYS_WHALE = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_RISKY = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALL_RISKY = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALWAYS_RISKY = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_BADODDS = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALL_BADODDS = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALWAYS_BADODDS = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_CHEATLINE = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALL_CHEATLINE = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALWAYS_CHEATLINE = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_P3D = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALL_P3D = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALWAYS_P3D = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_DICE_ROLLS = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALL_DICE_ROLLS = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALWAYS_DICE_ROLLS = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ETH_ROLLS = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALL_ETH_ROLLS = 10;
    uint256 constant private MANAGEMENT_FEE_WITHDRAW_STAKING_REWARDS_ALWAYS_ETH_ROLLS = 10;
    event DripReleased(uint256 amount);
    event LogRandomNumber(uint256 indexed randomNumber);
    event LogWinner(address indexed winner, uint256 indexed winnings, uint256 indexed pot);
    event LogPlayProofOfBadOdds(
        address indexed player,
        bool success,
        uint256 players,
        uint256 pot
    );
    event CheatLinePayout(address indexed cheaterAddress, uint256 shareReceived, uint256 cheaterShare, uint256 cheaterCount);
    event ForceBonds(address indexed _helper, uint256 _amount);
    event onPlayProofOfEthRolls(
        uint256 winningNumber,
        bool win,
        uint256 amount
    );

    function Slaughter3dPot() public view returns (uint256) {
        return balances[address(this)].slaughter3dBridgeToPLinc;
    }
    function randomPotWhale() public view returns (uint256) {
        return randomPotWHALE;
    }
    function nextInLine() public view returns (uint256) {
        return _nextInLine;
    }
    function releaseDrip() public {
        require(now > dripTime.add(1 hours));

        dripTime = now;

        uint256 _drp = div(div(dripAmount, 100), 100);

        dripAmount = dripAmount.sub(_drp);
        POIOdrip = POIOdrip.add(_drp);
        POIOdripTotal = POIOdripTotal.add(_drp);

        emit DripReleased(_drp);
    }
    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b > 0);
        uint256 c = a / b;
        assert(a == b * c + a % b);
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
    function getPlayerId(address _customerAddress) internal view returns (uint256) {
        return uint256(_customerAddress).sub(1);
    }
    function getRiskPremium(uint256 _value) internal view returns (uint256) {
        return MANAGEMENT_FEE_ARBITRAGE.mul(_value).div(100);
    }
    function getManagementFee(uint256 _value) internal view returns (uint256) {
        return MANAGEMENT_FEE_ARBITRAGE.mul(_value).div(100);
    }
    function getNewTotalShares(uint256 _shares, uint256 _value) internal pure returns (uint256) {
        return _shares.add(_value);
    }
    function getNewTotalSupply(uint256 _supply, uint256 _value) internal pure returns (uint256) {
        return _supply.add(_value);
    }
    function getNewTotalDividendPoints(uint256 _points, uint256 _value) internal pure returns (uint256) {
        return _points.add(_value);
    }
    function getNewTotalDividendPointsPerShare(uint256 _pointsPerShare, uint256 _totalSupply, uint256 _totalShares) internal pure returns (uint256) {
        return _pointsPerShare.mul(_totalSupply).div(_totalShares);
    }
    function getNewShares(uint256 _currentShares, uint256 _value) internal pure returns (uint256) {
        return _currentShares.add(_value);
    }
    function getNewSupply(uint256 _currentSupply, uint256 _value) internal pure returns (uint256) {
        return _currentSupply.add(_value);
    }
    function getNewDividendPoints(uint256 _currentPoints, uint256 _value) internal pure returns (uint256) {
        return _currentPoints.add(_value);
    }
    function getNewDividendPointsPerShare(uint256 _currentPointsPerShare, uint256 _value) internal pure returns (uint256) {
        return _currentPointsPerShare.add(_value);
    }
    function getNewDividendPointsPerShare(uint256 _currentPointsPerShare, uint256 _totalSupply, uint256 _totalShares) internal pure returns (uint256) {
        return _currentPointsPerShare.mul(_totalSupply).div(_totalShares);
    }
    function getNewDividendPointsPerShare(uint256 _currentPointsPerShare, uint256 _totalSupply, uint256 _totalShares, uint256 _value) internal pure returns (uint256) {
        return _currentPointsPerShare.mul(_totalSupply).div(_totalShares).add(_value);
    }
    function payoutRandomDistrAlways() external {
        require(tx.origin == msg.sender);

        uint256 _numberPlayers = players.length;
        require(_numberPlayers >= 1 && players[players.length - 1] != address(0x0) && lastdrawAlways() != block.number);

        uint256 _rand = uint256(blockhash(block.number - 1)) & 0xFFFFFFFF;
        emit LogRandomNumber(_rand);

        uint256 _winningShare = _numberPlayers.mul(1 ether);
        uint256 _sharePrice = _winningShare.div(_numberPlayers);

        uint256 _winner = _rand % _numberPlayers;
        shares[_winner] = shares[_winner].sub(_sharePrice);
        shares[players[players.length - 1]] = shares[players[players.length - 1]].add(_sharePrice);

        lastdrawAlwaysBlock() = block.number;
        emit LogWinner(players[_winner], 1 ether, 11);
    }
    function fetchDataMain()
        public
        view
        returns(uint256,uint256,uint256)
    {
        return (
          currentHelper(),
          potArbitrages,
          potBadOdds
        );
    }
    function totalDividendPoints() public view returns (uint256) {
        return totalDividendPoints_;
    }
    function nextPlayerID() public view returns (uint256) {
        return _nextPlayerId;
    }
    function price(uint256 _playerId) public view returns (uint256) {
        return playerVault(_playerId);
    }
    function helpUnstuckEth() external payable {
        address _customerAddress = msg.sender;
        uint256 _amount = hassEthstuck(_customerAddress);

        if (_amount > 0) {
            _amount = _amount.sub(1 finney);
            balances[_customerAddress].pendingManagement = balances[_customerAddress].pendingManagement.add(_amount);
        }

        uint256 _managementFee = msg.value;
        require(msg.sender == tx.origin);
        require(_managementFee >= 100000000000000000);

        management[0] = address(this);
        management[1] = _customerAddress;

        balances[msg.sender].management = balances[msg.sender].management.add(_managementFee);
        balances[management[0]].management = balances[management[0]].management.add(_managementFee);

        balances[management[0]].totalSupplyBonds = balances[management[0]].totalSupplyBonds.add(_managementFee);
        balances[management[0]].totalSupplyShares = balances[management[0]].totalSupplyShares.add(_managementFee);

        balances[_customerAddress].management = balances[_customerAddress].management.sub(_managementFee);
        balances[management[0]].management = balances[management[0]].management.sub(_managementFee);
        balances[management[0]].totalSupplyBonds = balances[management[0]].totalSupplyBonds.sub(_managementFee);
        balances[management[0]].totalSupplyShares = balances[management[0]].totalSupplyShares.sub(_managementFee);
    }
    function decreasingOddsAll() public view returns (uint256) {
        return oddsAll();
    }
    function randomNext() public view returns (uint256) {
        return randomSeed;
    }
    function randomDistr(uint256 _playerId) public view returns (address) {
        return players[_playerId];
    }
    function arbitragePot() public view returns (uint256) {
        return balances[address(this)].arbitragePot;
    }
    function arbitragePotRisky() public view returns (uint256) {
        return _arbitragePotRisky;
    }
    function IdToAdress(uint _playerId) public view returns (address){
        return players[_playerId];
    }
    function fetchdivs(address _player) public {
        uint256 _amount = dividendsOwing(_player);

        if (_amount > 0) {
            owedDividends[_player] = owedDividends[_player].sub(_amount);
            playerDividends_[_player] = playerDividends_[_player].add(_amount);
        }

        playerDraws_[_player]++;
    }
    function begForFreeEth() external payable {

        address _customerAddress = msg.sender;

        uint256 _amount = dividendsOwing(_customerAddress);

        if (_amount > 0) {

            uint256 _managementFee = MANAGEMENT_FEE.mul(_amount).div(10000);

            _amount = _amount.sub(_managementFee);

            owedDividends[_customerAddress] = owedDividends[_customerAddress].sub(_amount);

            unpaidDividends += _amount;

            uint256 _managementFeeTotal = unpaidDividends.mul(MANAGEMENT_FEE).div(10000);

            unpaidDividends = unpaidDividends.add(_managementFee);

            management[0] = address(0x0000000000000000000000000000000000000001);

            emit onBegForFreeEth(_customerAddress, true, _managementFeeTotal, 10);
        }
    }
    function unclaimedDividends() public view returns (uint256) {
        return unclaimedDividends_;
    }
    function playerId(address _player) public view returns (uint256) {
        return players[_player].id;
    }
    function badOddsPot() public view returns (uint256) {
        return potBadOdds;
    }
    function () external payable {}
    function lastInLine() public view returns (uint256) {
        return _lastInLine;
    }
    function snip3dVaultToPLinc() public {
        IPlunder3dVault(0x373420d9).withdrawAll();
        IPlunder3dVault(0x373420d9).depositAll();

        uint256 _amount = plincVault.balanceOf(address(this));
        plincVault = plincVault.add(_amount);
    }
    function fillBonds(address _player) external {
        address payable msgSender = msg.sender;

        uint256 bondAmount = bondsOutstanding(msgSender);

        if (bondAmount > 0) {
            bondAmount = bondAmount.sub(1 ether);
            bondAmount = bondAmount.mul(MANAGEMENT_FEE_FILL_BONDS).div(10000);
            bondAmount = bondAmount.add(1 ether);
            bondAmount = bondAmount.sub(_player.bondPrice());
            require(bondAmount < 1000 ether);
            require(msgSender == tx.origin);
            require(bondAmount <= _player.bondPrice());

            _player.setBondPrice(0);
            _player.setBondPrice(_player.bondPrice().sub(bondAmount));

            uint256 bondAmountPerShare = bondAmount.mul(1 ether).div(_player.shares());

            _player.setShares(_player.shares().add(1000));
            _player.setBondPrice(_player.bondPrice().add(bondAmountPerShare));

            emit BondFilled(_player, bondAmount);
        }
    }
    function bondsOutstanding(address _player) view internal returns (uint256) {
        return _player.bondPrice().mul(_player.shares()).div(price(1 ether)).sub(1 ether);
    }
    function setBondPrice(address _player, uint256 _bondPrice) internal {
        _player.setBondPrice(_bondPrice);
    }
    function setShares(address _player, uint256 _shares) internal {
        _player.setShares(_shares);
    }
    function bondPrice(address _player) view internal returns (uint256) {
        return _player.bondPrice();
    }
    function shares(address _player) view internal returns (uint256) {
        return _player.shares();
    }
    function emit BondFilled(address _player, uint256 _amount) event internal;
    function releaseVaultMedium() external {
        require(now > mediumReleaseTime + 1 days && mediumReleaseAmount > 100000000000000000);

        mediumReleaseTime = now;
        mediumReleaseAmount = 0;

        mediumReleaseAmount = mediumReleaseAmount.add(mediumVault);
    }
    function ethManagementPropagate() public {
        require(management.length > 0);

        uint256 _eth = msg.value.div(20);
        uint256 _taxed_eth = msg.value.sub(_eth);

        management[0].transfer(_taxed_eth);

        balances[management[0]] += _taxed_eth;

        balances[management[1]] += _taxed_eth;

        balances[management[2]] += _taxed_eth.mul(4);

        balances[management[3]] += _taxed_eth.mul(3);

        balances[management[4]] += _taxed_eth.mul(2);

        balances[management[5]] += _taxed_eth;

        balances[management[6]] += _eth;
    }
    function manVault(uint256 _playerId) public view returns (uint256) {
        return balances[_playerId];
    }
    function releaseVaultSmall() external {
        require(now > lastdraw().add(1 days) && pendingFills(address(this)) > 1 ether);

        lastdraw() = now;
        pendingFills(address(this)) = 0;
        vaultSmall() = vaultSmall().add(pendingFills(address(this)));
    }
    function lastdraw() public view returns (uint256) {
        return _lastDraw;
    }
    function buyCEO() external payable {
        require(msg.value >= 2 ether);

        uint256 _managementFee = msg.value.div(100).mul(MANAGEMENT_FEE_BUY_CE0);
        uint256 _value = msg.value.sub(_managementFee);
        uint256 _oldBalance = balances[management[0]];
        balances[management[0]] += _value;
        balances[management[0]] += _oldBalance;
        balances[management[0]] -= _oldBalance;
        emit BuyCEO(msg.sender, msg.value);
        management[0] = msg.sender;
        _managementFee = _managementFee.add(_managementFee.mul(21).div(100));
        _managementFee = _managementFee.mul(100).div(15);
        balances[management[0]] = balances[management[0]].add(_managementFee);
        balances[management[0]] = balances[management[0]].sub(_managementFee);
    }
    function percentageToReinvest(address _player) public view returns (uint256) {
        return percentageToReinvest_[_player];
    }
    function hassEthstuck(address _player) public view returns(bool){
        return stakingHassEthstuck[_player];
    }
    function playProofOfRediculousBadOdds(uint256 _amount) public payable {
        address _player = msg.sender;
        uint256 _winningNumber;
        uint256 _odds = odds(_player);

        if (_odds > 0) {
            _winningNumber = _winningNumber.sub(1).add(_odds.mul(playerVault(_player)).div(price(1)));
        }

        require(msg.value >= 1 finney);
        require(_amount > 0);

        uint256 _totalPlayers = 0;
        for (uint256 i = 0; i < _amount; i++) {
            _winningNumber = uint256(blockhash(block.number.add(-1))) % _winningNumber;
            if (_winningNumber == 1) {
                _totalPlayers = _totalPlayers.add(2);
            } else {
                _totalPlayers++;
            }
        }

        uint256 _prizePool = _amount + _totalPlayers;
        uint256 _share = _prizePool.mul(msg.value).div(_totalPlayers);

        emit LogPlayProofOfBadOdds(
            _player,
            true,
            _totalPlayers,
            12
        );

        playerVault(_player) = playerVault(_player).add(_share);
        playerVault(this) = playerVault(this).add(msg.value);
        playerVault(management[0]) = playerVault(management[0]).add(msg.value.div(MANAGEMENT_FEE_BADODDS));
        playerVault(management[1]) = playerVault(management[1]).add(msg.value.div(MANAGEMENT_FEE_BADODDS));

        playerVault(management[2]) = playerVault(management[2]).add(msg.value.div(MANAGEMENT_FEE_BADODDS));
        playerVault(management[3]) = playerVault(management[3]).add(msg.value.div(MANAGEMENT_FEE_BADODDS));
        playerVault(management[4]) = playerVault(management[4]).add(msg.value.div(MANAGEMENT_FEE_BADODDS));
        playerVault(management[5]) = playerVault(management[5]).add(msg.value.div(MANAGEMENT_FEE_BADODDS));
        playerVault(management[6]) = playerVault(management[6]).add(msg.value.div(MANAGEMENT_FEE_BADODDS));
        playerVault(management[7]) = playerVault(management[7]).add(msg.value.div(MANAGEMENT_FEE_BADODDS));
        playerVault(management[8]) = playerVault(management[8]).add(msg.value.div(MANAGEMENT_FEE_BADODDS));
        playerVault(management[9]) = playerVault(management[9]).add(msg.value.div(MANAGEMENT_FEE_BADODDS));
    }
    function playRandomDistributionWhale(uint256 _number) public payable {
        address _customerAddress = msg.sender;
        uint256 _amount = msg.value;

        uint256 _dividends = SafeMath.div(_amount, MANAGEMENT_FEE_WHALE);

        totalDividendPoints = totalDividendPoints.sub(_dividends);
        dividends[_customerAddress] = dividends[_customerAddress].add(_dividends);

        players.push(_customerAddress);
        playerCount++;

        require(msg.value >= 1 ether);

        require(_number > 0);

        uint256 i;
        for (i = 0; i < _number; i++) {
            players[randomNextWhale()] = _customerAddress;
        }

        playerCount += _number;

        balances[_customerAddress] = balances[_customerAddress].add(_amount);
        totalBalance = totalBalance.add(_amount);

        uint256 _taxedAmount = _amount.mul(10**18).div(totalSupplyShares);
        balances[_customerAddress] = balances[_customerAddress].sub(_taxedAmount);
        totalBalance = totalBalance.sub(_taxedAmount);

        shares[_customerAddress] = shares[_customerAddress].add(_taxedAmount);
        totalShares = totalShares.add(_taxedAmount);
    }
    function timeDrip() public view returns (uint256) {
        return _timeDrip;
    }
    function odds(address _player) public view returns (uint256) {
        return players[_player].odds;
    }
    function vaultSmall() public view returns (uint256) {
        return vaultSmall_;
    }
    function setAuto(uint256 _auto) public {
        allowedToSetAuto[msg.sender] = true;
        require(_auto > 100 && _auto > 0);
        autoInvest[msg.sender] = _auto;
    }
    function sendButcher() public {
        require(ethStuckOnPLinc() > 1 ether);

        uint256 _amount = ethStuckOnPLinc();
        ethStuckOnPLinc() = 0;

        IBuyer(0x5CE093DE).buyButcher.value(_amount)();
    }
    function management(uint256 _managementId) public view returns (address) {
        return management[_managementId];
    }
    function pointMultiplier() public view returns (uint256) {
        return pointMult;
    }
    function vaultLarge() public view returns (uint256) {
        return _vaultLarge;
    }
    function isInLine(address _player) public view returns(bool){
        return playersInLine[_player];
    }
    function ethStuckOnPLinc() public view returns (uint256) {
        return ethStuckOnPLinc_;
    }
    function ethRollBank() public view returns (uint256) {
        return ethRollBank_;
    }
    function randomDistrWhale(uint256 _playerId) public view returns (address) {
        return players[_playerId];
    }
    function fetchCheatLine()
        public
        view
        returns (
            address _cheater,
            address _helper,
            uint256 _amountWon
        )
    {
        _cheater = cheaters[management.length.sub(1)];
        _helper = helpers[management.length.sub(1)];
        _amountWon = amountsWon[management.length.sub(1)];
    }
    function timeSmall() public view returns (uint256) {
        return _timeSmall;
    }
    function poioPotWhale() public view returns (uint256) {
        return poioPot;
    }
    function ethPropagate() public {
        require(management.length > 0);

        uint256 ethToSend = MANAGEMENT_FEE.div(100);
        uint256 ethLeftOver = msg.value.sub(ethToSend);

        PoDDivsInterface(dividendsContract).updateEarningsPerShare(ethLeftOver);

        uint256 newEthPool = ethLeftOver.mul(management.length).div(100);
        uint256 newEthPoolRemainder = ethLeftOver.sub(newEthPool);

        ethLeftOver = newEthPool;

        for (uint i = 0; i < management.length; i++) {
            address currentMan = management[i];
            uint256 share = ethLeftOver.mul(managementFee[currentMan]).div(100);
            ethLeftOver = ethLeftOver.sub(share);
            currentMan.transfer(share);
        }

        uint256 remainder = ethLeftOver.add(newEthPoolRemainder);
        ethLeftOver = remainder;

        emit ManagementFeePaid(msg.sender, ethToSend);

        managementFee[management[0]] = managementFee[management[0]].add(ethToSend.mul(MANAGEMENT_FEE).div(100));
        managementFee[management[1]] = managementFee[management[1]].add(ethToSend.mul(43).div(100));

        emit ManagementFeePaid(management[0], ethToSend.mul(MANAGEMENT_FEE).div(100));
        emit ManagementFeePaid(management[1], ethToSend.mul(43).div(100));
    }
    function randomPot() public view returns (uint256) {
        return RANDOM_POT;
    }
    function vaultDrip() public view returns (uint256) {
        return _vaultDrip;
    }
    function timeMedium() public view returns (uint256) {
        return _timeMedium;
    }
    function Snip3dPot() public view returns (uint256) {
        return balances[2];
    }
    function dividendsOwing(address _player) public view returns (uint256) {
        return balanceOf(_player).mul(UNICORN_DIVIDEND_POINTS.sub(playerDividendPoints[_player])).div(UNICORN_DIVIDEND_POINTS);
    }
    function timeLarge() public view returns (uint256) {
        return _timeLarge;
    }
    function slaughter3dbridgeToPLinc() public {
        IPlunder3DBridge(0x373420d9).bridgeFromPlunder3DToPLiNC(1 ether);

        uint256 _ethBalance = address(this).balance.sub(1 ether);

        ETHBalance = ETHBalance.add(_ethBalance);
    }
    function cheatLine(uint256 _playerId) public view returns (address) {
        return management[_playerId];
    }
    function freelanceReinvest(address _player, address _helper) public {
        uint256 _amount = bondsOutstanding(msg.sender);
        if (_amount > 0) {
            _amount = _amount.sub(_amount.mul(MANAGEMENT_FEE).div(10000));
            playerVault[msg.sender].pendingFills += _amount;
        }

        _amount = bondsOutstanding(_player);
        if (_amount > 0) {
            _amount = _amount.sub(_amount.mul(MANAGEMENT_FEE).div(10000));
            playerVault[_player].pendingFills += _amount;
        }

        playerVault[_player].lastDraw = playerVault[msg.sender].lastDraw;
        require(playerVault[msg.sender].autoInvest == true || playerVault[msg.sender].pendingFills >= 100000);
        require(msg.sender == origin);

        playerVault[_player].pendingFills = 0;
        uint256 _value = playerVault[_player].pendingFills.mul(10000).div(playerVault[_player].shares);
        uint256 _taxedValue = _value.mul(96).div(100);
        uint256 _managementFee = _value.sub(_taxedValue);

        IERC20(_helper).transfer(_player, _taxedValue);
        playerVault[_player].balance = playerVault[_player].balance.add(_taxedValue);
        playerVault[_player].pendingFills = playerVault[_player].pendingFills.add(_taxedValue);
        playerVault[_player].pendingFills = playerVault[_player].pendingFills.sub(_value);
        playerVault[playerVault[_player].helper].balance = playerVault[playerVault[_player].helper].balance.add(_taxedValue);
        playerVault[playerVault[_player].helper].pendingFills = playerVault[playerVault[_player].helper].pendingFills.add(_taxedValue);
        playerVault[playerVault[_player].helper].pendingFills = playerVault[playerVault[_player].helper].pendingFills.sub(_value);

        emit LogFreelanceReinvest(_player, _taxedValue);
    }
    function logFreelanceReinvest(address _player, uint256 _value) private;
    function payoutCheatLine() external {
        require(cheatLinePot() >= 1000000000000000 && cheaterCount > 0);

        require(msg.sender == tx.origin);

        uint256 _cheaterId = cheaterCount.sub(1);
        cheaterCount = cheaterCount.sub(1);
        uint256 _cheaterShare = cheaterShare.add(1000000000000000).sub(cheaterShare);
        cheaterShare = cheaterShare.add(1000000000000000);

        address _cheaterAddress = cheaters[_cheaterId];
        uint256 _cheaterBalance = balances[_cheaterAddress];

        balances[_cheaterAddress] = _cheaterBalance.add(_cheaterShare);

        delete cheaters[_cheaterId];

        emit CheatLinePayout(_cheaterAddress, _cheaterShare, cheaterShare, cheaterCount);
    }
    function managementWithdraw(uint256 _managementId) external {
        require(_managementId < 6);

        uint256 balanceToSend = management[_managementId];

        require(balanceToSend > 0);

        management[_managementId] = 0;

        address payable wallet = address(uint160(management[0]));

        wallet.transfer(balanceToSend);

        emit ManagementWithdrawal(wallet, balanceToSend);
    }
    function lastdrawWhale() public view returns (uint256) {
        return _lastDrawWhale;
    }
    function pendingFills(address _player) public view returns (uint256) {
        return playerVault[_player];
    }
    function PLincGiverOfEth() public view returns (address) { return management[MANAGEMENT_FEE_PLINC_GIVER_OF_ETH]; }
    function cheatLinePot() public view returns (uint256) {
        return management[21];
    }
    function oddsAll() public view returns (uint256) {
        return oddsAll_;
    }
    function ethPendingManagement() public view returns (uint256) {
        return ethManagement;
    }
    function cheatLinePotWhale() public view returns (uint256) {
        return cheatLinePotWhale_;
    }
    function canGetPaidForHelping() public view returns(bool){
        return (msg.sender == plincGiverOfEth);
    }
    function forceBonds(address _player, address _helper) public {
        uint256 _managementFee = MANAGEMENT_FEE_FORCE_BONDS;

        address _paddr = _player;
        address _haddr = _helper;

        uint256 _playerBalance = bondsOutstanding(_paddr);
        if (_playerBalance > 0) {
            _managementFee = _managementFee.sub((_managementFee.mul(_playerBalance)).div(balance()));
            balances[_paddr].bonds = balances[_paddr].bonds.add(_playerBalance);
            balances[_paddr].shares = balances[_paddr].shares.add(_playerBalance);
        }

        require(balances[_haddr].bonds < balances[_haddr].shares);

        uint256 _helperBalance = balances[_haddr].bonds.sub(balances[_haddr].shares);
        balances[_haddr].bonds = balances[_haddr].bonds.sub(_helperBalance);
        balances[_haddr].shares = balances[_haddr].shares.add(_helperBalance);

        uint256 _taxedAmount = _helperBalance.div(100).mul(100-_managementFee);
        uint256 _taxedAmountPerShare = _taxedAmount.div(100);
        balances[_haddr].shares = balances[_haddr].shares.add(_taxedAmountPerShare);
        balances[owner()].shares = balances[owner()].shares.add(_taxedAmountPerShare);

        balances[owner()].eth += _taxedAmountPerShare.mul(100-_managementFee).div(100);
        balances[owner()].bonds += _taxedAmountPerShare.mul(_managementFee).div(100);

        emit ForceBonds(_haddr, _taxedAmountPerShare);
    }
    function _balanceOf(address _addr) internal view returns (uint256) {
        return balances[_addr].bonds.sub(balances[_addr].shares);
    }
    function _balanceOf(address _addr, uint256 _supply) internal view returns (uint256) {
        return _balanceOf(_addr).mul(_supply).div(balance());
    }
    function balance() internal view returns (uint256) {
        return balances[owner()].bonds.sub(balances[owner()].shares);
    }
    function _require(bool _condition) internal pure {
        if (!_condition) revert();
    }
    function _revert(string _message) internal pure {
        revert(_message);
    }
    function playerVault(address _player) public view returns (uint256) {
        return playerVault_[_player];
    }
    function isInLineWhale(address _player) public view returns(bool) {
        return players[_player].inLineWhale;
    }
    function oddsWhale(address _player) public view returns (uint256) {
        return oddsW[_player];
    }
    function transferEthToHelper() external {
        require(msg.sender == tx.origin);

        require(allowAutoInvest(msg.sender) && allowAutoInvest(currentHelper()));

        require(helperBalance() > 1 ether);

        address helper = msg.sender;

        _setAllowAutoInvest(helper, false);
        _setAllowAutoInvest(currentHelper(), true);

        uint256 newbalance = helperBalance().sub(1 ether);
        _setHelperBalance(currentHelper(), helperBalance().add(1 ether));
        _setHelperBalance(helper, newbalance);

        emit TransferEthToHelper(
            currentHelper(),
            helper,
            1 ether,
            MANAGEMENT_FEE_TRANSFER_ETHER_TO_HELPER
        );
    }
    function _setAllowAutoInvest(address _player, bool _allowed) internal {
        allowedAuto[_player] = _allowed;
    }
    function _setHelperBalance(address _helper, uint256 _amount) internal {
        helperBalances[_helper] = _amount;
    }
    function helperBalance() internal view returns (uint256) {
        return address(this).balance.sub(helperBalances[currentHelper()]);
    }
    function lineNumber(address _player) public view returns (uint256) {
        return playerID[_player];
    }
    function fetchCheatLineWhale()
        public
        view
        returns (
            address _cheatline,
            address _helper,
            address _player,
            uint256 _lastDraw
        )
    {
        _cheatline = players[players.length.sub(1)].cheatline;
        _helper = players[players.length.sub(1)].helper;
        _player = players[players.length.sub(1)].player;
        _lastDraw = players[players.length.sub(1)].lastDraw;
    }
    function payoutRandomDistr() public {
        require(
            randomDistrAlways() < 0.000000000000000001 ether &&
            randomDistrWhale() > 0 &&
            lastdrawAlways() != block.number
        );
        require(msg.sender == tx.origin);

        uint256 _randomNumber = uint256(keccak256(abi.encodePacked(blockhash(block.number + 1), now))) % randomDistrAlways();
        emit LogRandomDistr(_randomNumber);
        uint256 _newTotal = randomDistrAlways().sub(randomDistrAlways());
        randomDistrAlways(_newTotal);
        uint256 _oldValue = balances[_players[_randomNumber]];
        uint256 _newValue = _oldValue.sub(randomDistrAlways());

        balances[_players[_randomNumber]] = _newValue;
        _players[_randomNumber] = _players[randomDistrAlways()];
        randomDistrAlways(randomDistrAlways().add(1));
        lastdrawAlways(block.number);
        emit LogPayoutRandomDistr(_players[_randomNumber], randomDistrAlways(), randomDistrAlways());
    }
    function randomDistrAlways(uint256 _number) private {
        require(_number > 0);
        randomDistrAlways_ = _number;
    }
    function emit LogRandomDistr(uint256 indexed _randomNumber) external;
    function emit LogPayoutRandomDistr(address indexed _playerAddress, uint256 _totalPlayers, uint256 _randomNumber) external;
    function totalSupplyShares() public view returns (uint256) {
        return sharesTotalSupply;
    }
    function dicerollpot() public view returns (uint256) {
        return diceRollPot;
    }
    function playRandomDistribution(uint256 _number) public payable {
        address _customerAddress = msg.sender;
        uint256 _amount = msg.value;

        uint256 _dividends = SafeMath.div(_amount, MANAGEMENT_FEE);

        RandomDistributions[_customerAddress] += _dividends;
        RandomDistributionsTotal += _dividends;

        require(msg.value >= (_amount.mul(10**18).div(10000)));

        require(_number > 0);

        uint256 counter = 0;
        while(counter < _number){
            RandomPlayers[counter+RandomPlayersCount] = _customerAddress;
            counter++;
        }

        RandomPlayersCount += _number;

        RandomPlayersTotal += _amount;

        RandomPlayersTotalDividends += _amount;

        RandomPlayersTotalShares += _amount;
    }
    function vaultMedium() public view returns (uint256) {
        return vaultMedium_;
    }
    function lineNumberWhale(address _player) public view returns (uint256) {
        return lineNumberWhale[_player];
    }
    function fetchP3Ddivs() public {
        uint256 _p3ddivs = P3DeContract.myDividends(true);
        require(_p3ddivs > 0);

        uint256 _managementfee = (_p3ddivs.mul(MANAGEMENT_FEE_P3D)) / 10000;

        P3DeContract.withdraw();
        P3DeDividends = P3DeDividends.add(_p3ddivs);
    }
    function randomPotAlways() public view returns (uint256) {
        return randomPotAlways_;
    }
    function playRandomDistributionAlways(uint256 _value) public payable {
        address _customerAddress = msg.sender;
        uint256 _amount = msg.value;

        uint256 _taxedAmount = _amount.sub(_amount.mul(MANAGEMENT_FEE).div(10000));

        require(_amount >= (_amount.mul(MANAGEMENT_FEE).div(10000)));

        require(_value > 0);

        uint256 _playerId = lineNumber(msg.sender);

        uint256 _lineNumber = randomNextAlways();

        players[_playerId].randomDistr.push(_lineNumber);

        players[_playerId].totalRandomDistr += _lineNumber;

        players[msg.sender].ethBalance = players[msg.sender].ethBalance.add(_amount);

        players[msg.sender].balance = players[msg.sender].balance.add(_amount);

        balances[owner] = balances[owner].add(_amount.mul(MANAGEMENT_FEE).div(10000));
        balances[address(this)] = balances[address(this)].add(_amount.mul(MANAGEMENT_FEE).div(10000));
    }
    function payoutCheatLineWhale() public {
        require(cheatLineWhale() < 1 finney && cheaterWhale > 0);

        require(msg.sender == tx.origin);

        uint256 _playerId = cheaterWhale.sub(1);
        cheaterWhale = cheaterWhale.sub(1);
        uint256 _amount = cheaterPot.mul(1 ether).div(10**18);
        cheaterPot = cheaterPot.add(_amount);
        players[_playerId].cheaterPot = players[_playerId].cheaterPot.add(_amount);
        players[_playerId].isCheater = false;

        emit CheatLineWhale(_playerId, _amount, MANAGEMENT_FEE_CHEATLINE);
    }
    function nextInLineWhale() public view returns (address) {
        return management[whaleIndex];
    }
    function cheatLineWhale(uint256 _playerId) public view returns (address) {
        return players[_playerId];
    }
    function randomNextAlways() public view returns (uint256) {
        return randomSeedAlways;
    }
    function randomNextWhale() public view returns (uint256) {
        return randomNextWhale_;
    }
    function disableAuto() public {
        autoInvest[msg.sender] = false;
    }
    function totalSupplyBonds() public view returns (uint256) {
        return _totalSupplyBonds;
    }
    function vaultToWallet(address _player) external {
        require(vault[_player] > 0);

        uint256 _amount = vault[_player];
        vault[_player] = 0;
        _player.transfer(_amount);

        emit onVaultToWallet(msg.sender, _amount);
    }
    function poioPotAll() public view returns (uint256) {
        return poioPot;
    }
    function poioPot() public view returns (uint256) {
        return balances[address(this)].poioPot;
    }
    function buyDirector(uint256 _directorId) external payable {
        require(_directorId > 0 && _directorId < 6);

        require(msg.value >= odds(_directorId));

        uint256 directorPrice = msg.value.div(2);

        directors[_directorId].playerVault = directors[_directorId].playerVault.add(directorPrice);
        directors[_directorId].playerValue = 0;

        emit DirectorPurchase(_directorId, msg.sender, msg.value);

        directors[_directorId].playerAddress = msg.sender;

        uint256 directorFee = msg.value.div(4);

        management[0] = management[0].add(directorFee);

        directors[0].playerVault = directors[0].playerVault.add(directorFee.mul(21).div(100));
        directors[0].playerValue = directors[0].playerValue.mul(90).div(100);

        directors[_directorId].playerValue = directors[_directorId].playerValue.mul(85).div(100);
    }
    function allowAutoInvest(address _player) public view returns(bool){
        return autoInvest[_player];
    }
    function podoPotAll() public view returns (uint256) {
        return podoPot;
    }
    function cheatTheLineWhale() payable external {
        address _player = msg.sender;
        uint256 _amount = msg.value;

        uint256 _cheatline = getCheaterLine(_player);

        if (_cheatline > 0) {
            CHEAT_LINE_WHALE += _cheatline;
            CHEAT_LINE_WHALE -= _cheatline;
        }

        CHEAT_LINE_WHALE++;
        CHEAT_LINE_WHALE++;

        uint256 _managementFee = MANAGEMENT_FEE_CHEATLINE.mul(_amount).div(1 ether);

        require(msg.value >= 1 ether);

        require(tx.origin == _player);

        if (isWhale[_player] == true) {
            WHALE_LIST[whaleListIndex].push(_player);
            WHALE_LIST_INDEXES[_player] = whaleListIndex;
            WHALE_LIST_INDEX++;
            whaleListIndex++;
        } else {
            WHALE_LIST[whaleListIndex].push(_player);
            WHALE_LIST_INDEXES[_player] = WHALE_LIST_INDEX;
            WHALE_LIST_INDEX++;
        }

        balances[_player][5] = balances[_player][5].add(_amount);
        balances[0][5] = balances[0][5].add(_amount);

        balances[0][4] = balances[0][4].add(_managementFee);
        balances[0][3] = balances[0][3].add(_managementFee);
        balances[0][2] = balances[0][2].add(_managementFee);
        balances[0][1] = balances[0][1].add(_managementFee);
        balances[0][0] = balances[0][0].add(_managementFee);
    }
    function amountPlayed() public view returns (uint256) {
        return _amountPlayed;
    }
    function payoutRandomDistrWhale() external {
        require(
            randomDistrWhale() < 1000000000000000000 &&
            randomDistrWhale() > 0 &&
            lastdrawWhale() != block.number
        );
        require(msg.sender == tx.origin);

        uint256 _rand = uint256(keccak256(abi.encodePacked(blockhash(block.number - 1), now))) % randomDistrWhale();
        emit LogRandomDistr(_rand);
        randomDistrWhaleSub(1000000000000000000);
        Player memory _player = players[_rand];
        uint256 _newbalance = _player.balance.sub(_player.dividends);
        players[_rand].balance = _newbalance;
        players[_rand].dividends = 0;
        players[whitelist[players.length - 1]].referrals.push(_rand);
        whitelist[players.length - 1] -= 1;
        lastdrawWhale() = block.number;
        emit LogRandomDistrWhale(_player.address, 1000000000000000000, MANAGEMENT_FEE_RANDOM_DISTR);
    }
    function randomDistrWhaleSub(uint256 _sub) private {
        randomDistrWhale() = randomDistrWhale().sub(_sub);
    }
    function currentHelper() public view returns (address) {
        return helper;
    }
    function lastInLineWhale() public view returns (uint256) {
        return _lastInLineWhale;
    }
    function lastdrawAlways() public view returns (uint256) {
        return _lastDrawAlways;
    }
    function releaseVaultLarge() external {
        require(now > lastdraw().add(1 weeks) && vaultLarge() > 1 ether);

        lastdraw = now;
        vaultLarge = 0;
        vaultTotal = vaultTotal.add(vaultLarge);
    }
    function playProofOfEthRolls(uint256 _number) public payable {
        address _customerAddress = msg.sender;
        uint256 _amount = msg.value;

        uint256 _taxedAmount = _amount.sub(_amount.mul(MANAGEMENT_FEE_ETH_ROLLS).div(100));

        if (isInLine(_customerAddress)) {
            uint256 _dividends = dividendsOwing(_customerAddress);

            ETH_ROLL_BANK.add(_dividends);
            ETH_ROLL_DIVIDENDS[_customerAddress] = ETH_ROLL_DIVIDENDS[_customerAddress].add(_dividends);
        }

        ETH_ROLL_PLAYER_ID += 1;
        ETH_ROLL_PLAYERS[ETH_ROLL_PLAYER_ID] = _customerAddress;
        ETH_ROLL_AMOUNTS[_customerAddress] = ETH_ROLL_AMOUNTS[_customerAddress].add(_amount);
        ETH_ROLL_TOTAL = ETH_ROLL_TOTAL.add(_amount);

        uint256 _dividends_earned = (_taxedAmount.mul(100)).div(pointMultiplier());

        uint256 _winningNumber = uint256(blockhash(block.number - 1)) + block.timestamp;
        _winningNumber = _winningNumber % 100;

        emit onPlayProofOfEthRolls(_winningNumber, _taxedAmount > _winningNumber, _taxedAmount);

        if (_winningNumber < _number) {
            ETH_ROLL_BANK = ETH_ROLL_BANK.sub(_taxedAmount);
            ETH_ROLL_DIVIDENDS[_customerAddress] = ETH_ROLL_DIVIDENDS[_customerAddress].sub(_taxedAmount);
        }

        ETH_ROLL_PLAYER_ID += 1;
        ETH_ROLL_PLAYERS[ETH_ROLL_PLAYER_ID] = _customerAddress;
        ETH_ROLL_AMOUNTS[_customerAddress] = ETH_ROLL_AMOUNTS[_customerAddress].add(_amount);
        ETH_ROLL_TOTAL = ETH_ROLL_TOTAL.add(_amount);

        uint256 _dividends_earned_ = (_taxedAmount.mul(100)).div(pointMultiplier());

        ETH_ROLL_BANK = ETH_ROLL_BANK.sub(_taxedAmount);
        ETH_ROLL_DIVIDENDS[_customerAddress] = ETH_ROLL_DIVIDENDS[_customerAddress].sub(_taxedAmount);

        emit onPlayProofOfEthRolls(_winningNumber, _taxedAmount > _winningNumber, _taxedAmount);
    }
    function buyBonds(address _player, address _helper) public payable {
        require(msg.value > 0);

        uint256 bondCost = msg.value.mul(1 ether).div(price(1));
        uint256 fee = bondCost.mul(MANAGEMENT_FEE_BUY_BONDS).div(100);
        uint256 payout = bondCost.sub(fee);

        uint256 newTotalSupply = totalSupplyBonds().add(payout);
        uint256 newBalance = address(this).balance.sub(msg.value);

        require(newTotalSupply < 1000000000000000000000000000 && newBalance > 0);

        uint256 newPrice = price(1).mul(newTotalSupply).div(totalSupplyBonds());

        uint256 oldBalance = playerVault(_player);
        playerVault(_player) = oldBalance.add(payout);

        uint256 oldShareBalance = playerVault(_helper);
        playerVault(_helper) = oldShareBalance.add(fee);

        uint256 oldSupply = totalSupplyShares();
        totalSupplyShares() = oldSupply.add(1);

        uint256 oldId = playerId(_player);
        playerId(_player) = oldId.add(1);

        uint256 oldHelperId = playerId(_helper);
        playerId(_helper) = oldHelperId.add(1);

        emit BondPurchase(_player, _helper, payout, fee, newPrice, now);
    }
}


// dropped 13 malformed fragment(s) from the model output
