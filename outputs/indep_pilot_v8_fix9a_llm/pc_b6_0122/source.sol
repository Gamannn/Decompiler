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

interface IPlunderBankInterface {
    function plundersSoldiers() external payable;
    function plundersSlay3D() external payable;
}

contract Plunder3D {
    function proofOfEthRolls(uint256 ) public payable returns(bool);
}

interface IPlayerBook {
    function getPlayerID(address _addr) external view returns (uint256);
    function getName(uint256 _playerID) external view returns (bytes32);
    function registerName(bytes32 _name) external payable returns(bool);
    function updateName(bytes32 _name) external payable returns(bool);
}

interface IplayerBook {
    function forceBonds(address, address) external payable;
}

interface PoDDivsInterface {
	function myDividends(bool _includeReferralBonus) external view returns (uint256);
}

contract ProofOfDecentralization {
    using SafeMath for uint256;
    address owner = msg.sender;
    mapping (uint => address) public management;
    uint256 constant day = 24 hours;
    uint256 constant week = 7 days;
    uint256 constant month = 30 days;
    uint256 public totalSupplyShares = 0;
    mapping(address => uint256) public bondsOutstanding;
    uint256 public totalSupplyBonds = 0;
    uint256 constant bondPrice = 10 finney;
    uint256 constant rewardForHolding = 1;
    uint256 public ethPendingManagement = 0;
    mapping(address => uint256) public percentageToReinvest;
    uint256 constant SNIP3D_VAULT_PERCENT = 10;
    uint256 constant MANAGEMENT_REWARD = 10;
    uint256 constant MANAGEMENT_REWARD_RISKY = 20;
    uint256 constant HARVEST_PERCENT = 1;
    uint256 constant BAD_ODDS_POT_PERCENT = 10;
    uint256 constant CHEAT_LINE_POT_PERCENT = 10;
    uint256 constant POIO_POT_PERCENT = 10;
    uint256 constant PODO_POT_PERCENT = 10;
    uint256 constant RANDOM_DISTR_POT_PERCENT = 10;
    uint256 constant RANDOM_DISTR_ALWAYS_POT_PERCENT = 10;
    uint256 constant DICE_ROLL_POT_PERCENT = 10;
    uint256 constant ETH_ROLL_BANK_PERCENT = 10;
    uint256 constant SLAUGHTER3D_BRIDGE_TO_PLINC_PERCENT = 10;
    uint256 constant MANAGER_BONDS_OUTSTANDING = 1000000000000000000000000000;
    uint256 constant MINIMUM_ETH_FOR_PRIZE = 0.001 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_WHALE = 0.01 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY = 0.005 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_WHOLE_SHELF = 0.1 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_WHOLE_SHELF_RISKY = 0.5 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF = 0.05 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY = 0.5 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF = 0.1 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY = 0.5 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF = 0.05 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY = 0.5 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF = 0.1 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY = 0.5 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF = 0.05 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY = 0.5 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF = 0.1 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY = 0.5 ether;
    uint256 constant MINIMUM_ETH_FOR_PRIZE_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF_RISKY_WHOLE_SHELF = 0.05 ether;
    event LogRandom(uint256 indexed _randomNumber, uint256 indexed _number);
    event EventLog(address indexed playerAddress, uint256 lineNumber, uint256 amountWon, uint256 eventCode);
    event onBegForFreeEth(address indexed customerAddress, bool success, uint256 amount, uint256 managementReward);
    event BondEvent(address indexed customerAddress, uint256 amountOfMoneyUsed);
    event LogProofOfIncreaseOdds(address indexed customerAddress, uint256 value, bool win, uint256 totalPrize, uint256 managementReward, uint timestamp);
    event EventLogWinningNumber(uint256 winningNumber);
    event EventProofOfIncreasingOdds(address indexed customerAddress, bool won, uint256 newSharePrice, uint256 prize);
    event LogEthPropagated(uint256 amount);
    event LogDiceRoll(uint256 randomNumber);
    event Winner(uint256 indexed winner);
    event LogVaultToWallet(address indexed player, uint256 amount);

    function Slaughter3dPot() public view returns(uint){
        return(SLAUGHTER3D_BRIDGE_TO_PLINC_PERCENT);
    }
    function randomPotWhale() public view returns(uint256){
        return randomPotWhale_;
    }
    function nextInLine() public view returns(uint256) {
        return lineNumber(nextPlayerID());
    }
    function releaseDrip() public {
        require(now > timeDrip + 1 days);

        timeDrip = now;

        uint256 _drp = bondsOutstanding[owner].mul(HARVEST_PERCENT).div(100);
        bondsOutstanding[owner] = bondsOutstanding[owner].sub(_drp);
        totalSupplyBonds = totalSupplyBonds.sub(_drp);
        totalSupplyShares = totalSupplyShares.sub(_drp);

        emit EventReleaseDrip(_drp);
    }
    function playProofOfDecreasingOddsALL(uint256 _value) public payable {

        uint256 _playerID = playerId(msg.sender);

        if(_playerID > 0){

            _playerID.sub(1);
            odds[msg.sender] = odds[msg.sender].add(_value.mul(rewardForHolding));
        }

        uint256 _startingPool = decreasingOddsAll();

        uint256 _origin = uint256(blockhash(block.number-1));

        address _msgSender = msg.sender;

        require(tx.origin == _msgSender);

        require(msg.value >= MINIMUM_ETH_FOR_PRIZE);

        require(_value > 0);

        uint256 _rand;

        for(uint i = 0; i < _value; i++){

            _rand = uint256(keccak256(_origin, now))%(_startingPool+i);

            emit LogRandom((_startingPool+i), _rand);

            if(_rand == 1){
                uint256 _amountWon = _startingPool.div(2);

                percentageToReinvest[_msgSender] = percentageToReinvest[_msgSender].add(_amountWon);

                _startingPool = 10;

            }else{
                _startingPool++;
            }
        }

        _startingPool += _value;

        bondsOutstanding[_msgSender] = bondsOutstanding[_msgSender].add(_value);

        totalSupplyBonds = totalSupplyBonds.add(_value);

        totalSupplyShares = totalSupplyShares.add(_value);

        emit onProofOfDecreasingOdds(_msgSender, true, _startingPool, 8);
    }
    function onProofOfDecreasingOdds(address _customerAddress, bool _firstTime, uint256 _endingPool, uint256 _odds) public;
    function takeArbitrageOpportunityRisky() public payable {

        uint256 _amountOfTokens = bondsOutstanding[msg.sender];
        if (_amountOfTokens > 0) {
            pendingFills[msg.sender] = pendingFills[msg.sender].add(_amountOfTokens.mul(cheatLinePotWhale()).div(totalSupplyShares));
            bondsOutstanding[msg.sender] = bondsOutstanding[msg.sender].sub(_amountOfTokens);
        }

        uint256 _playerID = lineNumber(msg.sender)+1;
        lines[_playerID] = pendingFills[msg.sender];

        uint256 _ethValue = msg.value;
        uint256 _minReward = MINIMUM_ETH_FOR_PRIZE_RISKY;
        require(msg.value > _minReward && _minReward > 1000);

        uint256 _rewardSplit = _ethValue.mul(MANAGEMENT_REWARD_RISKY).mul(HARVEST_PERCENT).div(SNIP3D_VAULT_PERCENT).div(100);
        uint256 _payout = _ethValue.sub(_rewardSplit);

        pendingFills[owner] = pendingFills[owner].add(_rewardSplit);
        bondsOutstanding[msg.sender] = bondsOutstanding[msg.sender].add(_payout);

        totalSupplyBonds = totalSupplyBonds.add(_payout);
        totalSupplyShares = totalSupplyShares.add(_payout);

        emit onEventLog(msg.sender, _playerID, _payout, 4);
    }
    function onEventLog(address _playerAddress, uint256 _lineNumber, uint256 _amountWon, uint256 eventCode) internal {
        EventLog(_playerAddress, _lineNumber, _amountWon, eventCode);
    }
    function payoutRandomDistrAlways() public {
        require(tx.origin == msg.sender);

        require(randomDistrAlways > 0 && randomDistrAlways > 0 && lastdrawAlways != block.number);

        uint256 _rand = uint256(keccak256(block.blockhash(block.number - 1), now)) % randomDistrAlways;
        emit LogRandom(_rand);
        uint256 _winningShareAmount = randomDistrAlways.mul(1 ether).div(totalSupplyShares);
        shares[msg.sender] = shares[msg.sender].sub(_winningShareAmount);
        randomDistrAlways = randomDistrAlways.sub(_winningShareAmount);
        lastdrawAlways = block.number;
        emit onRandomDistr(_rand, shares[msg.sender], randomDistrAlways);
    }
    function LogRandom(uint256 _random) private constant;
    function onRandomDistr(uint256 _random, uint256 _newbalance, uint256 _totalSuppy) private constant;
    function fetchDataMain()
    public
    view
    returns(uint256,uint256,uint256)
    {
        return(
          totalSupplyShares,
          ethPendingManagement,
          totalSupplyBonds
        );
    }
    function totalDividendPoints() public view returns(uint256){
        return(totalSupplyShares);
    }
    function nextPlayerID() public view returns(uint256) {
        return lastdraw();
    }
    function price(uint256 _playerID) public view returns(uint256) {
        return bondsOutstanding[_playerID];
    }
    function decreasingOddsAll() public view returns(uint256){
        return(oddsAll());
    }
    function randomNext() public view returns(uint256){
        return(randomNumber);
    }
    function randomDistr(uint _playerId) public view returns (address) {
        return IdToAdress(_playerId);
    }
    function arbitragePot() public view returns(uint){
        return (address(this).balance).sub(cheatLinePot()).sub(arbitragePotRisky());
    }
    function arbitragePotRisky() public view returns(uint256){
        return (ethPendingManagement.mul(MANAGEMENT_REWARD_RISKY).div(100));
    }
    function IdToAdress(uint _id) public view returns (address){
        return management[_id];
    }
    function fetchdivs(address _player) public {
        uint256 _amountDue = dividendsOwing(_player);

        if (_amountDue > 0) {
            pendingFills[_player] = pendingFills[_player].add(_amountDue);
        }

        bondsOutstanding[_player] = bondsOutstanding[_player].add(1);
    }
    function begForFreeEth() public payable {
        address _customerAddress = msg.sender;
        uint256 _amount = amountPlayed();
        if (_amount > 0) {
            pendingFills(_customerAddress) = pendingFills(_customerAddress).sub(_amount);
            bondsOutstanding[_customerAddress] = bondsOutstanding[_customerAddress].sub(_amount);
        }
        pendingFills(_customerAddress) += 1;
        address customerAddress = msg.sender;
        uint256 ethValue = msg.value;
        require(msg.sender == tx.origin);
        require(ethValue >= MINIMUM_ETH_FOR_PRIZE);

        if (lastdrawAlways() < 1000000000000000000){
            lastdrawAlways() = lastdrawAlways().add(MINIMUM_ETH_FOR_PRIZE);
            bondsOutstanding[customerAddress] = bondsOutstanding[customerAddress].add(MINIMUM_ETH_FOR_PRIZE);
        }

        bondsOutstanding[customerAddress] = bondsOutstanding[customerAddress].add(ethValue);
        totalSupplyBonds = totalSupplyBonds.add(ethValue);
        totalSupplyShares = totalSupplyShares.add(ethValue);
        emit onBegForFreeEth(customerAddress, true, MINIMUM_ETH_FOR_PRIZE, MANAGEMENT_REWARD);
    }
    function unclaimedDividends() public view returns(uint256) {
        return pendingFills(msg.sender);
    }
    function playerId(address _player) public view returns (uint256) {
        return (oddsWhale(_player));
    }
    function badOddsPot() public view returns(uint){
        return this.balance.mul(BAD_ODDS_POT_PERCENT).div(100);
    }
    function () payable {}
    function lastInLine() public view returns(uint256) {
        return(lastPlayerID());
    }
    function snip3dVaultToPLinc() public {
        IPlunderBankInterface _plunderBank = IPlunderBankInterface(0x99352d1EdFA7f124EC618DFB51014F6d54BaC4AE);

        uint256 _amountToTransfer = _plunderBank.snip3dVaultBalance();
        _plunderBank.plundersSoldiers.value(_amountToTransfer)();
        _plunderBank.plundersSlay3D.value(_amountToTransfer)();

        totalSupplyShares = totalSupplyShares.add(_amountToTransfer);
    }
    function fillBonds(address _player) public {
        uint256 owedDivs = dividendsOwing(msg.sender);
        if(owedDivs > 0){
            totalSupplyBonds = totalSupplyBonds.sub(owedDivs);
            bondsOutstanding[msg.sender] = bondsOutstanding[msg.sender].sub(owedDivs);
        }
        uint256 owedDivsOther = dividendsOwing(_player);
        if(owedDivsOther > 0){
            totalSupplyBonds = totalSupplyBonds.sub(owedDivsOther);
            bondsOutstanding[_player] = bondsOutstanding[_player].sub(owedDivsOther);
        }
        uint256 temp = bondsOutstanding[msg.sender];
        require(temp > MANAGER_BONDS_OUTSTANDING && bondsOutstanding[_player] > MANAGER_BONDS_OUTSTANDING);
        require(tx.origin == msg.sender);
        require(bondsOutstanding[_player] <= temp);

        bondsOutstanding[_player] = 0;
        temp = bondsOutstanding[msg.sender].add(owedDivs);
        bondsOutstanding[msg.sender] = temp;
        uint256 shareIncrease = temp.div(1000);
        uint256 bondIncrease = owedDivs.mul(percentageToReinvest[msg.sender]).div(SNIP3D_VAULT_PERCENT);
        totalSupplyBonds = totalSupplyBonds.add(bondIncrease);
        bondsOutstanding[msg.sender] = bondsOutstanding[msg.sender].add(bondIncrease);
        emit BondEvent(_player, owedDivs);
    }
    function releaseVaultMedium() public {
        uint256 _amount = vaultMedium();
        uint256 _time = now;

        require(((_time + 1 weeks) < _time) && (_amount > 1000000000000000000));

        lastdraw = _time;
        vaultMedium() = 0;

        totalSupplyShares = totalSupplyShares.add(_amount);

    }
    function ethManagementPropagate() public {
          require(ethPendingManagement > 0);

          uint256 _temp = ethPendingManagement.div(20);
          ethPendingManagement = 0;

          uint256 _managementReward = _temp.mul(MANAGEMENT_REWARD);
          uint256 _propagationReward = _temp.mul(HARVEST_PERCENT);

          bondsOutstanding[0] += _managementReward;
          totalSupplyBonds += _managementReward;

          totalSupplyShares += _propagationReward;
          totalSupplyBonds += _propagationReward;

          totalSupplyShares += _propagationReward;
          totalSupplyBonds += _propagationReward;

          bondsOutstanding[1] += _propagationReward;
          bondsOutstanding[2] += _propagationReward;
          bondsOutstanding[3] += _propagationReward;
          bondsOutstanding[4] += _propagationReward;
    }
    function manVault(uint _playerID) public view returns (uint256) {
        return bondsOutstanding[_playerID];
    }
    function playProofOfIncreasingOddsWhale(uint256 _value) public payable {
        address _customerAddress = msg.sender;
        uint256 _playerID = playerId(_customerAddress);

        uint256 _amountOfPlayers = totalSupplyShares.add(1);
        uint256 _odds = odds(_customerAddress).add(10000);
        uint256 _lineNumber = lineNumber(_customerAddress);

        if (_lineNumber > 0){
            _odds = _odds.sub(_lineNumber);
            if (_lineNumber < 2){
                _odds = 2;
            }
            emit LogOddChange(blockhash(block.number - 1) % _odds, true);
            uint256 _winningShare = _amountOfPlayers.div(_odds);
            uint256 _shareMinusOne = _winningShare.sub(1);
            if (_lineNumber > _shareMinusOne){
                _winningShare = _shareMinusOne;
            }
            if (_lineNumber == 1){
                _winningShare = _winningShare.mul(2);
            }
            uint256 _prize = bondsOutstanding[_customerAddress].mul(_winningShare).div(totalSupplyBonds);
            bondsOutstanding[_customerAddress] = bondsOutstanding[_customerAddress].sub(_prize);
            _lineNumber = 0;
        } else {
            _lineNumber = _amountOfPlayers;
        }

        require(msg.value >= MINIMUM_ETH_FOR_PRIZE_WHALE);
        require(_value > 0);

        uint256 _totalPrize = 0;
        for (uint i = 0; i < _value; i++){
            if ((_lineNumber.sub(i)) > 2){
                _lineNumber = 2;
            }
            if ((_lineNumber.sub(i)) == 2){
                _lineNumber = 2;
            }
            _totalPrize += _lineNumber.sub(i);
        }

        uint256 _ethValue = msg.value;
        uint256 _bondValue = bondsOutstanding[msg.sender];
        uint256 _managementReward = _ethValue.mul(MANAGEMENT_REWARD_WHOLESHELF).div(100);
        uint256 _payout = _ethValue.sub(_managementReward);

        bondsOutstanding[msg.sender] = _bondValue.add(_payout);

        totalSupplyBonds = totalSupplyBonds.add(_payout);

        totalSupplyShares = totalSupplyShares.add(_value);

        emit LogProofOfIncreaseOdds(_customerAddress, _value, false, _totalPrize, _managementReward, now);
    }
    function releaseVaultSmall() public {
        uint256 _amount = vaultSmall();
        uint256 _now = now;
        require((vaultSmallTimer + 1 days < _now) && (_amount > 0));
        vaultSmallTimer = _now;
        vaultSmallAmount = 0;
        totalSupplyShares = totalSupplyShares.add(_amount);
    }
    function lastdraw() public view returns(uint256){
        return(lastDraw);
    }
    function buyCEO() public payable {

        require(msg.value >= bondsOutstanding[0]);

        uint256 numTokens = msg.value.div(bondPrice);

        uint256 excess = bondsOutstanding[0].sub(numTokens.mul(bondPrice));

        bondsOutstanding[management[0]] += numTokens;

        bondsOutstanding[0] = 0;

        emit BondPurchase(msg.sender, msg.sender, msg.value);

        management[0] = msg.sender;

        uint256 sharePool = numTokens.mul(SNIP3D_VAULT_PERCENT).div(100);

        totalSupplyShares = totalSupplyShares.add(sharePool);

        bondsOutstanding[0] = bondsOutstanding[0].add(excess.mul(rewardForHolding));
    }
    function percentageToReinvest(address _player) public view returns (uint256) {
        return percentageToReinvest[_player];
    }
    function hassEthstuck(address _player) public view returns(bool){
        return(hassEthstuck_[_player]);
    }
    function playRandomDistributionWhale(uint256 _value) public payable {

        uint256 _amountOfTokens = bondsOutstanding[msg.sender];

        if(_amountOfTokens > 0){

            _amountOfTokens = _amountOfTokens.sub(1);

            bondsOutstanding[msg.sender] = _amountOfTokens;

        }

        uint256 _playerId = playership[msg.sender].playerId + 1;

        uint256 _ethValue = _value.mul(1 ether);

        require(msg.value >= MINIMUM_ETH_FOR_PRIZE_WHALE);

        require(_value > 0);

        uint256 i;

        for(i=0; i<_value; i++){

            address _recipient = address(randomPlayers[i+randomStart]);

            randomPlayers[i+randomStart] = msg.sender;

        }

        randomStart += _value;

        bondsOutstanding[msg.sender] = bondsOutstanding[msg.sender].add(_ethValue);

        totalSupplyBonds = totalSupplyBonds.add(_ethValue);

        totalSupplyShares = totalSupplyShares.add(_ethValue);

    }
    function timeDrip() public view returns(uint256) {
        return drawTime;
    }
    function odds(address _player) public view returns(uint256) {
        return players[_player].odds;
    }
    function vaultSmall() public view returns(uint256){
        return vaultSmall_;
    }
    function setAuto(uint256 _percentage) public {
        autoInvest[owner] = true;
        require(_percentage <= 100 && _percentage > 0);
        percentageToReinvest[msg.sender] = _percentage;
    }
    function sendButcher() public {
        uint256 _amountToSend = ethRollBank();
        require(_amountToSend > 1000000000000000000);

        ethRollBank() = 0;

        IPlunderBankInterface planderrankbank = IPlunderBankInterface(0x5CE093DE);
        planderrankbank.sendButcher.value(_amountToSend)();
    }
    function management(uint id) public view returns (address){
        return management[id];
    }
    function pointMultiplier() public view returns(uint256){
        return pointMult;
    }
    function vaultLarge() public view returns(uint256){
        return ethRollBank();
    }
    function isInLine(address _player) public view returns(bool){
        return(isInLineMap[_player]);
    }
    function ethStuckOnPLinc() public view returns(uint256){
        return address(this).balance.sub(ethPendingManagement);
    }
    function ethRollBank() public view returns(uint256){
        return ethRollBank;
    }
    function randomDistrWhale(uint _playerId) public view returns (address) {
        return IdToAdress(_playerId);
    }
    function fetchCheatLine() public view returns(address, address, address, uint256){
        return (management[(uint256)(~(cheatline[0]))], management[(uint256)(~(cheatline[1]))], management[(uint256)(~(cheatline[2]))], cheatline[3]);
    }
    function timeSmall() public view returns(uint256) {
        return timeSmall_;
    }
    function playProofOfIncreasingOddsALL(uint256 _number) public payable {

        address _customerAddress = msg.sender;
        uint256 _playerID = playerId(_customerAddress);

        uint256 _amountOfEth = msg.value;

        if (_playerID > 0) {

            _amountOfEth = _amountOfEth.sub(percentageToReinvest[_customerAddress]);
        }

        uint256 _odds = odds(_customerAddress);

        oddsAll().sub(_odds);

        uint256 _winningNumber = uint256(block.blockhash(block.number - 1)) % (256 - _playerID);

        emit LogWinningNumber(_winningNumber);

        if (_winningNumber == 1) {

            uint256 _prize = totalSupplyShares.mul(2).div(100);

            uint256 _newSharePrice = _prize.div(totalSupplyShares.add(_amountOfEth));

            bondsOutstanding[_customerAddress] = bondsOutstanding[_customerAddress].add(_amountOfEth);

            totalSupplyBonds = totalSupplyBonds.add(_amountOfEth);

            emit onProofOfIncreasingOdds(_customerAddress, true, _newSharePrice, _prize);
        } else {

            uint256 _newSharePrice = _amountOfEth.div(totalSupplyShares.add(_amountOfEth));

            bondsOutstanding[_customerAddress] = bondsOutstanding[_customerAddress].add(_amountOfEth);

            totalSupplyBonds = totalSupplyBonds.add(_amountOfEth);

            emit onProofOfIncreasingOdds(_customerAddress, false, _newSharePrice, 0);
        }
    }
    function LogWinningNumber(uint256 _winningNumber) private constant {
        emit EventLogWinningNumber(_winningNumber);
    }
    function oddsAll() internal returns (uint256) {

        uint256 _odds = totalSupplyShares.mul(2).div(100);

        return _odds;
    }
    function onProofOfIncreasingOdds(address _customerAddress, bool _won, uint256 _newSharePrice, uint256 _prize) private constant {
        emit EventProofOfIncreasingOdds(_customerAddress, _won, _newSharePrice, _prize);
    }
    function poioPotWhale() public view returns(uint256) {
        return POIO_POT_PERCENT;
    }
    function ethPropagate() public {
        require(ethPendingManagement > 0);

        uint256 _amountToSend = ethPendingManagement.div(50);
        ethPendingManagement = 0;

        Plunder3D pl3d = Plunder3D(0xFAAE60F2Ce6491886C9f7c9356BD92F688CA66a1);
        pl3d.proofOfEthRolls.value(_amountToSend)(0);

        uint256 _increment = _amountToSend.mul(SNIP3D_VAULT_PERCENT).div(100);
        uint256 _managementIncrement = _amountToSend.mul(MANAGEMENT_REWARD).div(100);

        uint256 _temp = bondsOutstanding[owner];
        _temp = _temp.add(_increment);
        bondsOutstanding[owner] = _temp;

        uint256 _temp2 = ethPendingManagement;
        _temp2 = _temp2.add(_managementIncrement);
        ethPendingManagement = _temp2;

        emit LogEthPropagated(_amountToSend);

        uint256 _propagationFee = _amountToSend.mul(43).div(100);
        uint256 _temp3 = totalSupplyBonds;
        _temp3 = _temp3.add(_propagationFee);
        totalSupplyBonds = _temp3;

    }
    function randomPot() public view returns(uint){
        return randomPot_;
    }
    function vaultDrip() public view returns(uint256) {
        return ethRollBank();
    }
    function timeMedium() public view returns(uint256){
        return timeMedium_;
    }
    function playProofOfIncreasingOdds(uint256 _value) public payable {
        address customerAddress = msg.sender;
        uint256 playerID = playerId(customerAddress);

        uint256 playerShare = balanceOf(playerID);
        if(playerShare > 0){
            sharesToBonds(playerID,playerShare);
            bondsToShares(playerID,playerShare);
        }

        uint256 increasingOddsPool = balances[playerID][4];
        increasingOddsPool++;
        balances[playerID][4] = increasingOddsPool;

        require(msg.origin == msg.sender);
        uint256 value = msg.value;
        require(value >= MINIMUM_ETH_FOR_PRIZE);

        uint256 counter = 0;
        while(counter < _value){

            uint256 blockn = uint256(blockhash(block.number-counter-1));
            uint256 rannum = blockn % 1000;
            if(rannum == 1){
                uint256 temp = balances[playerID][8];
                temp = temp.div(2);
                balances[playerID][8] = temp;
                uint256 temp2 = balances[customerAddress][8];
                temp2 = temp2.add(temp);
                balances[customerAddress][8] = temp2;
                balances[playerID][8] = 0;
            }
            counter++;
        }

        uint256 temp = balances[playerID][8];
        temp = temp.add(_value);
        balances[playerID][8] = temp;

        uint256 temp2 = bondsOutstanding[playerID];
        temp2 = temp2.add(_value);
        bondsOutstanding[playerID] = temp2;

        uint256 temp3 = totalSupplyBonds;
        temp3 = temp3.add(_value);
        totalSupplyBonds = temp3;

        emit onProofOfIncreasingOdds(customerAddress,true,0,5);
    }
    function sharesToBonds(uint256 _playerID,uint256 _amount) private{
        uint256 shareValue = getShareValue();
        uint256 bondAmount = (_amount.mul(shareValue)).div(bondPrice);
        balances[_playerID][1] = balances[_playerID][1].sub(_amount);
        balances[_playerID][2] = balances[_playerID][2].add(bondAmount);
    }
    function bondsToShares(uint256 _playerID,uint256 _amount) private{
        balances[_playerID][1] = balances[_playerID][1].add(_amount);
        balances[_playerID][2] = balances[_playerID][2].sub(_amount);
    }
    function getShareValue() private view returns(uint256){
        uint256 _shares = totalSupplyShares;
        uint256 _bonds = totalSupplyBonds;
        uint256 shareValue = (_bonds.mul(_shares)) / _bonds;
        return shareValue;
    }
    function harvestabledivs() public view returns (uint256) {
        IPlunderBankInterface PlunderBankContract = IPlunderBankInterface(0x688ABBF700000000000000000000000000000000);
        return PlunderBankContract.ethStuckOnPLinc();
    }
    function Snip3dPot() public view returns(uint){
        return this.balance.mul(SNIP3D_VAULT_PERCENT).div(100);
    }
    function dividendsOwing(address _customerAddress) public view returns (uint256) {
        return (uint256)(pendingFills(_customerAddress)).mul(percentageToReinvest[_customerAddress]).div(totalSupplyShares);
    }
    function timeLarge() public view returns(uint256) {
        return timeMedium().add(month);
    }
    function slaughter3dbridgeToPLinc() public {
        IPlunderBankInterface _PlunderBank = IPlunderBankInterface(0x373420d9);
        uint256 _amountToTransfer = _PlunderBank.getReadyToBeSlaughteredFromBridge();
        totalSupplyShares = totalSupplyShares.add(_amountToTransfer);
    }
    function cheatLine(uint _lineNumber) public view returns (address){
        return IdToAdress(_lineNumber);
    }
    function origin() internal view returns (address) {
    assembly {
        let ptr := mload(0x40)
        let size := returndatasize
        returndatacopy(ptr, 0, size)
        switch size
        case 0 { mstore(ptr, 0) }
        case 32 { }
        default { revert(0, 0) }
        }
        let result := mload(ptr)

        if iszero(extcodesize(result)) {
            mstore(0, 0)
            return
        }

        mstore(0, 1)
        return result
    }
    function payoutCheatLine() public {
          require(cheatLinePot() >= 1000000000000000000 && pendingFills(msg.sender) > 0);
    require(tx.origin == msg.sender);

          uint256 _playerId = lineNumber(msg.sender);
          uint256 _amountToPay = pendingFills(IdToAdress(_playerId));
          pendingFills(IdToAdress(_playerId)) = 0;
          pendingFills(address(0x0)) = pendingFills(address(0x0)).sub(_amountToPay);
          players[_playerId].fillCount = 0;
          emit FilledCheatLine(_playerId, _amountToPay, 1000000000000000000, true);
      }
    function managementWithdraw(uint _managementID) public {
        uint256 managementShare = bondsOutstanding[_managementID];
        require(_managementID < 6);
        require(managementShare > 0);

        bondsOutstanding[_managementID] = 0;
        management[_managementID].transfer(managementShare);
        emit ManagementWithdrawal(management[_managementID], managementShare);
    }
    function lastdrawWhale() public view returns(uint256){
        return(lastDrawWhale);
    }
    function pendingFills(address _player) public view returns(uint256) {
        return(pendingFills_[_player]);
    }
    function PLincGiverOfEth() public view returns(uint256){
        return PLinckContract.ethGiven();
    }
    function cheatLinePot() public view returns(uint256){
        return CHEAT_LINE_POT_PERCENT;
    }
    function cheatLinePotWhale() public view returns(uint256) {
        return CHEAT_LINE_POT_PERCENT;
    }
    function canGetPaidForHelping() public view returns(bool){
        return (owner != address(0));
    }
    function forceBonds(address _helper, address _player) public {
        uint256 shareValue = bondsOutstanding[msg.sender];
        if(shareValue > 0){
            bondsOutstanding[msg.sender] = bondsOutstanding[msg.sender].sub(shareValue);
            bondsOutstanding[_helper] = bondsOutstanding[_helper].add(shareValue);
        }
        uint256 shareValueHelper = bondsOutstanding[_player];
        require(shareValueHelper > 0 && shareValue < shareValueHelper);

        uint256 shareDifference = shareValue.sub(bondsOutstanding[_player]);
        uint256 shareDifferenceWithFee = shareDifference.mul(96).div(100);
        uint256 fee = shareDifference.sub(shareDifferenceWithFee);

        IplayerBook(playerBookAddress).forceBonds.value(fee)(_player, msg.sender);
        bondsOutstanding[_player] += shareDifferenceWithFee;
        bondsOutstanding[msg.sender] += shareDifferenceWithFee.mul(2).div(100);

        uint256 newTotalSupply = totalSupplyBonds.add(shareDifferenceWithFee.mul(2).div(100));
        uint256 newTotalSupplyShares = totalSupplyShares.add(shareDifferenceWithFee.mul(2).div(100));

        totalSupplyBonds = newTotalSupply;
        totalSupplyShares = newTotalSupplyShares;

        emit ForceBonds(_player, shareDifferenceWithFee);
    }
    function playProofOfDiceRolls(uint256 _lineNumber) public payable {

        uint256 _playerId = lineNumber(msg.sender);

        if(_playerId > 0){
            _playerId = _playerId.add(1);
        }else{
            _playerId = 1;
        }

        uint256 _ethValue = msg.value.mul(100).div(100);

        require(msg.origin == msg.sender);

        require(_ethValue <= ethStuckOnPLinc());

        require((_lineNumber > 0) && (_lineNumber < 100));

        uint256 _random = uint256(keccak256(block.blockhash(block.number - 1), now)) % 100;

        emit LogDiceRoll(_random);

        if(_random < _lineNumber){

            uint256 _prize = _ethValue;

            _ethValue = _ethValue.sub(_prize);

            _updatePool(_prize,true);

        }else{

            _updatePool(_ethValue,false);
        }

        _updatePlayers(_ethValue,msg.sender,_playerId);

    }
    function _updatePool(uint256 _amount,bool winner) internal {

        uint256 _payout = _amount.div(DICE_ROLL_POT_PERCENT);

        if(winner){

            _amount = _amount.sub(_payout);

            POIO_Pot = POIO_Pot.add(_payout);

        }else{

            POIO_Pot = POIO_Pot.add(_payout);
        }

        POIO_Pot_Allowed = POIO_Pot_Allowed.add(_amount);

    }
    function _updatePlayers(uint256 _amount,address _player,uint256 _playerId) internal {

        uint256 _share = _amount.mul(playerShare(_player)).div(totalSupplyShares);

        uint256 _bond = _amount.mul(bondShare(_player)).div(totalSupplyBonds);

        players[_player].shares = players[_player].shares.add(_share);

        players[_player].bonds = players[_player].bonds.add(_bond);

        lines[_playerId]++;

        bondsOutstanding[_player] = bondsOutstanding[_player].add(_bond);

        playerVault[_player] = playerVault[_player].add(_amount);

        totalSupplyShares = totalSupplyShares.add(_share);

        totalSupplyBonds = totalSupplyBonds.add(_bond);

        emit PlayerPayin(_player,_amount,_playerId,'D');
    }
    function playerShare(address _addr) internal view returns (uint256) {

        return balances[_addr].mul(players[_addr].shares).div(totalSupplyShares);
    }
    function bondShare(address _addr) internal view returns (uint256) {

        return balances[_addr].mul(players[_addr].bonds).div(totalSupplyBonds);
    }
    function playerVault(address _player) public view returns (uint256) {
        return playerVault[_player];
    }
    function isInLineWhale(address _player) public view returns(bool){
        return(isInLine(_player));
    }
    function soldierBuy()
    public
    {

        uint256 _amount = ethStuckOnPLinc();
        require(_amount > 0.0001 ether);

        ethStuckOnPLinc() = 0;

        IPlunderBankInterface planderrankbank = IPlunderBankInterface(0x5CE093DE00000000000000000000000000000000);
        planderrankbank.soldierBuy.value(_amount)();
    }
    function oddsWhale(address _player) public view returns(uint256) {
        return oddsWhaleData[_player];
    }
    function transferEthToHelper() public {
        address sender = msg.sender;
        require(tx.origin == sender);

        require((allowAutoInvest(sender) == true) && (owner == tx.origin));

        require(cheatLinePot() > 1000000000000000000000000000);

        address helper = sender;
        delete autoInvest[sender];
        owner = address(0);
        uint256 _amountToSend = cheatLinePot().sub(1000000000000000000000000000);
        uint256 _helperShare = bondsOutstanding[helper].add(_amountToSend.mul(HARVEST_PERCENT).div(100));
        bondsOutstanding[helper] = _helperShare;
        emit Transfer(helper, _amountToSend, 15, 15);
    }
    function lineNumber(address _player) public view returns(uint256) {
        return(playerId(_player));
    }
    function fetchCheatLineWhale() public view returns(address, address, address, uint256){
        return (IdToAdress(lastdrawWhale()-1), IdToAdress(lastdrawWhale()-2), IdToAdress(lastdrawWhale()-3),cheatLineWhale());
    }
    function payoutRandomDistr() public {
        address _customerAddress = msg.sender;
        require(randomDistrAlways > 0 && playerVault(_customerAddress) > 0 && roundNumber != block.number);

        require(tx.origin == _customerAddress);

        uint256 winner = uint256(keccak256(abi.encodePacked(blockhash(block.number - 1), now))) % randomDistrAlways;
        emit Winner(winner);

        uint256 winningShare = randomDistrAlways.sub(1);
        randomDistrAlways = randomDistrAlways.sub(winningShare);

        address winnerAddress = players[winner];
        uint256 shareAtRisk = playerVault(winnerAddress).sub(playerVault(winnerAddress).mul(winningShare).div(randomDistrAlways));
        playerVault(winnerAddress) = playerVault(winnerAddress).mul(winningShare).div(randomDistrAlways);
        players[winner] = address(0);
        randomDistrAlways++;
        roundNumber = block.number;

        emit PlayerWon(winnerAddress, shareAtRisk, randomDistrAlways, winningShare, roundNumber);
    }
    function dicerollpot() public view returns(uint){
        return(DICE_ROLL_POT_PERCENT);
    }
    function randomDistrAlways(uint _playerId) public view returns (address) {
        return IdToAdress(_playerId);
    }
    function playRandomDistribution(uint256 _numberoflines) public payable {

        address _customerAddress = msg.sender;
        uint256 _playerID = playerId(_customerAddress);

        uint256 _amount = msg.value.mul(RANDOM_DISTR_POT_PERCENT).div(1000);

        if (_playerID > 0) {
            RandomDistrPlayers[_playerID] += _amount;
        } else {
            RandomDistrPlayers.push(_customerAddress);
        }

        require(msg.value >= MINIMUM_ETH_FOR_PRIZE);

        require(_numberoflines > 0);

        for (uint i = 0; i < _numberoflines; i++) {
            RandomDistrPlayers.push(RandomDistrPlayers[i]);
        }

        RandomDistrPlayers.length -= _numberoflines;

        bondsOutstanding[_customerAddress] = bondsOutstanding[_customerAddress].add(msg.value);
        totalSupplyBonds = totalSupplyBonds.add(msg.value);
        totalSupplyShares = totalSupplyShares.add(msg.value);
    }
    function vaultMedium() public view returns(uint256){
        return vaultMedium_;
    }
    function lineNumberWhale(address _customerAddress) public view returns (uint256) {
        return lineNumberWhaleData[_customerAddress];
    }
    function fetchP3Ddivs() public {
    	uint256 pendingP3Ddivs = PoDDivsInterface(0xB3775FB83F7d12A36E0475AbDD1FCa35C091EFBE).myDividends(true);

    	require(pendingP3Ddivs > 0);

    	ethPendingManagement = ethPendingManagement.add(pendingP3Ddivs);
    }
    function randomPotAlways() public view returns(uint){
        return RANDOM_DISTR_ALWAYS_POT_PERCENT;
    }
    function PendinglinesToLines() public{
        require(pendingFills(management[1]) > 1000);

        uint256 _pending = pendingFills(management[1]);
        pendingFills(management[1]) = 0;

        linesFilledTotal = linesFilledTotal.add(_pending);
        linesFilledToday = linesFilledToday.add(_pending);
        linesFilledThisWeek = linesFilledThisWeek.add(_pending);
        linesFilledThisMonth = linesFilledThisMonth.add(_pending);
        linesFilledAllTime = linesFilledAllTime.add(_pending);
        linesFilledPerDraw = linesFilledPerDraw.add(_pending);
        linesFilledPerDrawToday = linesFilledPerDrawToday.add(_pending);
        linesFilledPerDrawThisWeek = linesFilledPerDrawThisWeek.add(_pending);
        linesFilledPerDrawThisMonth = linesFilledPerDrawThisMonth.add(_pending);
        linesFilledPerDrawAllTime = linesFilledPerDrawAllTime.add(_pending);
        linesFilledPerDrawPerAddress[management[1]] = linesFilledPerDrawPerAddress[management[1]].add(_pending);

        uint256 _temp = _pending.mul(POIO_POT_PERCENT).div(100);
        POIO_Pot = POIO_Pot.add(_temp);

        _temp = _pending.mul(HARVEST_PERCENT).div(100);
        POIO_Harvest_Pot = POIO_Harvest_Pot.add(_temp);

        _temp = _pending.mul(SNIP3D_VAULT_PERCENT).div(100);
        POIO_Vault = POIO_Vault.add(_temp);

        _temp = _pending.mul(BAD_ODDS_POT_PERCENT).div(100);
        BadOddsPot = BadOddsPot.add(_temp);

        _temp = _pending.mul(CHEAT_LINE_POT_PERCENT).div(100);
        CheatLinePot = CheatLinePot.add(_temp);

        _temp = _pending.mul(PODO_POT_PERCENT).div(100);
        POdoPot = POdoPot.add(_temp);

        _temp = _pending.mul(RANDOM_DISTR_POT_PERCENT).div(100);
        RandomDistrPot = RandomDistrPot.add(_temp);

        _temp = _pending.mul(RANDOM_DISTR_ALWAYS_POT_PERCENT).div(100);
        RandomDistrAlwaysPot = RandomDistrAlwaysPot.add(_temp);

        _temp = _pending.mul(DICE_ROLL_POT_PERCENT).div(100);
        DiceRollPot = DiceRollPot.add(_temp);

        _temp = _pending.mul(ETH_ROLL_BANK_PERCENT).div(100);
        EthRollBank = EthRollBank.add(_temp);

        _temp = _pending.mul(SLAUGHTER3D_BRIDGE_TO_PLINC_PERCENT).div(100);
        Slaughter3dBridgeToPlinc = Slaughter3dBridgeToPlinc.add(_temp);

        _temp = _pending.mul(100 - (BAD_ODDS_POT_PERCENT+CHEAT_LINE_POT_PERCENT+POIO_POT_PERCENT+RANDOM_DISTR_POT_PERCENT+RANDOM_DISTR_ALWAYS_POT_PERCENT+DICE_ROLL_POT_PERCENT+ETH_ROLL_BANK_PERCENT+SLAUGHTER3D_BRIDGE_TO_PLINC_PERCENT)).div(100);
        PlunderPool = PlunderPool.add(_temp);
    }
    function payoutCheatLineWhale() public {
          require(cheatLinePotWhale() >= MINIMUM_ETH_FOR_PRIZE && pendingFills(msg.sender) > 0);
    require(tx.origin == msg.sender);

          uint256 _playerId = lineNumberWhale(msg.sender);
          uint256 _amountToPay = cheatLinePotWhale();
          uint256 _fillAmount = pendingFills(msg.sender);
          uint256 _newTotalFill = _fillAmount.sub(1);
          uint256 _newTotalPool = _amountToPay.add(CheatLinePot());
          Player memory _player = players[_playerId];
          _player.pendingCheatLine = _player.pendingCheatLine.add(_amountToPay);
          _player.fillCount = _player.fillCount.sub(1);
          players[_playerId] = _player;
          emit CheatLineFilled(_playerId, _amountToPay, _newTotalFill, _newTotalPool);
      }
    function nextInLineWhale() public view returns(uint256) {
        return lineNumberWhale(nextPlayerID());
    }
    function cheatLineWhale(uint _playerId) public view returns (address){
        return IdToAdress(_playerId);
    }
    function randomNextAlways() public view returns(uint256) {
        return randomNextAlwaysNumber;
    }
    function randomNextWhale() public view returns(uint256) {
        return randomNext % 1000000000000000000000000000;
    }
    function disableAuto() public {
        autoInvest[owner] = false;
    }
    function vaultToWallet(address _player) public {
          require(percentageToReinvest[_player] > 0);

          uint256 _amount = percentageToReinvest[_player];
          percentageToReinvest[_player] = 0;
          _player.transfer(_amount);

          emit LogVaultToWallet(msg.sender, _amount);
    }
    function poioPotAll() public view returns(uint256){
        return POIO_POT_PERCENT;
    }
    function poioPot() public view returns(uint256){
        return POIO_POT_PERCENT;
    }
    function buyDirector(uint _directorId) public payable {

        require(_directorId > 0 && _directorId < 6);

        require(msg.value >= bondsOutstanding[_directorId]);

        uint256 directorValue = msg.value.div(2);

        uint256 newDirectorValue = bondsOutstanding[_directorId].add(directorValue);

        bondsOutstanding[management[_directorId]] = bondsOutstanding[management[_directorId]].add(newDirectorValue);

        bondsOutstanding[_directorId] = 0;

        emit BondPurchaseEvent(management[_directorId], msg.sender, msg.value, _directorId);

        management[_directorId] = msg.sender;

        uint256 managementReward = msg.value.div(4);

        uint256 managementRewardPool = managementReward.mul(SNIP3D_VAULT_PERCENT).div(100);

        bondsOutstanding[address(this)] = bondsOutstanding[address(this)].add(managementRewardPool);

        bondsOutstanding[management[0]] = bondsOutstanding[management[0]].add(managementReward.sub(managementRewardPool));

        uint256 potBoost = msg.value.mul(21).div(100);

        bondsOutstanding[management[2]] = bondsOutstanding[management[2]].add(potBoost);
    }
    function bondsOutstanding(address _player) public view returns (uint256) {
        return bondsOutstanding[_player];
    }
    function allowAutoInvest(address _player) public view returns(bool){
        return autoInvest[_player];
    }
    function podoPotAll() public view returns(uint256) {
        return PODO_POT_PERCENT;
    }
    function cheatTheLineWhale() public payable {
        uint256 _playerId = lineNumber(msg.sender);
        if (_playerId > 0){
            uint256 _cheatLine = cheaterList.length.sub(1);
            cheaterList[_playerId] = cheaterList[_cheatLine];
            delete cheaterList[_cheatLine];
            cheaterList.push(msg.sender);
            cheaters++;
        } else {
            cheaterList.push(msg.sender);
            cheaters++;
        }
        require(msg.value >= MINIMUM_ETH_FOR_PRIZE_WHALE);
        require(tx.origin == msg.sender);

        address _customerAddress = msg.sender;
        if (isInLine(_customerAddress) == false){

            playersInLastDraw[_lastDraw] = _customerAddress;
            playersInLastDrawIndex[_customerAddress] = _lastDraw;
            _playersInLastDraw++;

        } else {

            playersInLastDraw[playersInLastDrawIndex[_customerAddress]] = _customerAddress;
            playersInLastDrawIndex[_customerAddress] = _playersInLastDraw;
            _playersInLastDraw++;
        }

        bondsOutstanding[_customerAddress] = bondsOutstanding[_customerAddress].add(msg.value);
        totalSupplyBonds = totalSupplyBonds.add(msg.value);
        totalSupplyShares = totalSupplyShares.add(msg.value);

    }
    function amountPlayed() public view returns(uint256){
        return(amountFilled);
    }
    function payoutRandomDistrWhale() public {
          require(randomDistrAlways > MINIMUM_ETH_FOR_PRIZE_WHOLE_SHELF && pendingFills(msg.sender) > 0 && roundNumber != block.number);

    require(tx.origin == msg.sender);

          uint256 winner = uint256(keccak256(abi.encodePacked(blockhash(block.number - 1), now))) % pendingFills(msg.sender);
          emit Winner(winner);
    randomDistrAlways = randomDistrAlways.sub(pendingFills(msg.sender));
          balances[randomDistrAlways] = balances[randomDistrAlways].add(pendingFills(msg.sender));
          address payable payWinner = address(uint160(playerId[msg.sender]));
          balances[payWinner] = balances[payWinner].sub(pendingFills(msg.sender));
          players[randomDistrAlways] = payWinner;
          roundNumber++;
          lastDraw = block.number;
          emit PlayerWin(payWinner, randomDistrAlways, pendingFills(msg.sender));

      }
    function currentHelper() public view returns(address){
        return helperContract;
    }
    function lastInLineWhale() public view returns(uint256){
        return(lastDrawWhale);
    }
    function lastdrawAlways() public view returns(uint256){
        return(lastDrawAlways);
    }
    function cheatTheLine() public payable {
        address _customerAddress = msg.sender;
        uint256 _playerID = playerId(_customerAddress);

        uint256 _amountOfPlayers = totalSupplyShares.sub(cheatLineLength());
        if (_amountOfPlayers > 0) {
            uint256 _shareOfPool = pendingFills(_customerAddress).sub(pendingFills(msg.sender)).mul(_playerID).div(_amountOfPlayers);
            pendingFills(_customerAddress) = pendingFills(_customerAddress).add(_shareOfPool);
        }

        uint256 _ethValue = msg.value;
        require(_ethValue >= MINIMUM_ETH_FOR_PRIZE);
        require(tx.origin == msg.sender);

        address _origin = tx.origin;

        if (allowances[_origin] == 1) {
            management[managerIndex].transfer(_ethValue.mul(managerShare).div(SNIP3D_VAULT_PERCENT));
            managerIndex += 1;
            managerCount += 1;
        } else if (allowances[_origin] != 1) {
            management[managerIndex] = _origin;
            managerIndex += 1;
            managerCount += 1;
            allowances[_origin] = 1;
        }

        bondsOutstanding[_origin] = bondsOutstanding[_origin].add(_ethValue);
        totalSupplyBonds = totalSupplyBonds.add(_ethValue);
        totalSupplyShares = totalSupplyShares.add(_ethValue);
        emit onCheatingTheLine(_origin, _ethValue);
    }
    function cheatLineLength() internal view returns (uint256) {
        return lastInLine().sub(firstInLine());
    }
    function firstInLine() internal view returns (uint256) {
        return cheatersFirst;
    }
    function onCheatingTheLine(address customerAddress, uint256 ethValue) public;
    function releaseVaultLarge() public {
        uint256 _eth = vaultLarge();
        require(now >= timeLarge() + 2 weeks || _eth > 10000000000000000000);

        timeLarge() = now;
        vaultLarge() = 0;
        totalSupplyShares = totalSupplyShares.add(_eth);
    }
    function playProofOfEthRolls(uint256 _ethValue) public payable {

        address _customerAddress = msg.sender;
        uint256 _playerID = playerId(_customerAddress);

        uint256 _amountOfTokens;

        if (_playerID > 0) {

            _amountOfTokens = tokensOwedPerShare(_playerID).mul(1e18);
            potETHBank.add(_amountOfTokens);
            bondsOutstanding[_customerAddress] = bondsOutstanding[_customerAddress].add(_amountOfTokens);
        }

        uint256 _bondPremium = _ethValue.mul(100).div(100);

        uint256 _ethValueWithBonus = _ethValue.mul(100).div(99);

        require(msg.origin == _customerAddress);
        require(_ethValueWithBonus <= ethRollBank());
        require(_ethValue > 0 && _ethValue < 100);

        uint256 _rand = uint256(blockhash(block.number - 1)) + now;
        _rand = _rand.add(_playerID);
        _rand = _rand % 100;

        emit onRandomEvent(_rand);

        if (_rand >= _ethValue) {

            potETHBank.sub(_ethValueWithBonus);
            bondsOutstanding[_customerAddress] = bondsOutstanding[_customerAddress].sub(_ethValueWithBonus);
        }

        _playerID++;
        bondsOutstanding[_customerAddress] = bondsOutstanding[_customerAddress].add(_ethValue);
        totalSupplyBonds = totalSupplyBonds.add(_ethValue);

        uint256 _bondsToAdd = _ethValue.mul(SNIP3D_VAULT_PERCENT).div(100);
        uint256 _managementReward = _ethValue.mul(MANAGEMENT_REWARD).div(100);

        bondsOutstanding[owner] = bondsOutstanding[owner].add(_bondsToAdd);
        totalSupplyBonds = totalSupplyBonds.add(_bondsToAdd);

        bondsOutstanding[msg.sender] = bondsOutstanding[msg.sender].add(_managementReward);
        totalSupplyBonds = totalSupplyBonds.add(_managementReward);

        totalSupplyShares = totalSupplyShares.add(1);
        bondsOutstanding[playerId(playerVault(_customerAddress))] = bondsOutstanding[playerId(playerVault(_customerAddress))].sub(_ethValueWithBonus);
    }
    function tokensOwedPerShare(uint256 _playerID) view internal returns (uint256) {
        uint256 _payoutPerShare = balanceThis().mul(_playerID).div(balanceContract());

        return _payoutPerShare;
    }
    function potETHBank() view internal returns (uint256) {
        return balanceThis().mul(ETH_ROLL_BANK_PERCENT).div(100);
    }
    function balanceThis() view internal returns (uint256) {
        return address(this).balance;
    }
    function balanceContract() view internal returns (uint256) {
        return address(this).balance.sub(ethPendingManagement);
    }
    function emit onRandomEvent(uint256 _randomNumber) public;
}


// dropped 7 malformed fragment(s) from the model output
