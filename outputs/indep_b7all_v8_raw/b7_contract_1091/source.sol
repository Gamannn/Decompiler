pragma solidity ^0.4.24;

contract ERC20Interface {
    function totalSupply() public view returns (uint256);
    function balanceOf(address _who) public view returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);

    function allowance(address _owner, address _spender) public view returns (uint256);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool);
    function approve(address _spender, uint256 _value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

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

contract GladiatorsCoreInterface {
    function createGladiatorBattle(
        address _gladiatorAddress,
        uint256 _gladiatorId,
        bool _isMale,
        uint256 _etherDeposit,
        uint16 _gladiatorClass
    )
        external payable returns (uint256);
}

contract GuildBankInterface {

    function depositToGuildBank(address _gladiator) external payable;

    function withdrawFromGuildBank(address _gladiator, uint256 _amount) external;

}

contract GladiatorUpgradesInterface {

    function getGladiatorUpgrades(address _gladiator) external view returns (uint256[3] upgrades);

    function getGladiatorUpgradeCost(uint256 _id) external view returns (uint256 cost);

    function upgradeGladiator(address _gladiator, uint256 _id) external payable;

}

interface SpectatorBetInterface {
    function placeBet(
        uint256 _gladiatorBattleId,
        uint256 _amount,
        bool _position
    ) external payable;

    function withdrawReward(
        uint256 _gladiatorBattleId
    ) external;

    function withdrawReturn(
        uint256 _gladiatorBattleId
    ) external;

    function updatePayoutRate(
        uint256 _gladiatorBattleId,
        uint256 _rate
    ) external;
}

contract SpectatorRewardsInterface {
    function requestRewardForSpectator(uint256 _spectatorId) external;
}

contract GladiatorBattlesInterface {
    function addTimeForOpponentSelectForGladiatorBattle(uint256 _gladiatorBattleId) external;
}

contract IGuildBankInterface {
    function depositToGuildBank(address _gladiatorAddress, uint256 _weiAmount) external payable;
    function withdrawFromGuildBank(address _gladiatorAddress, uint256 _weiAmount) external;
    function requestWithdrawalFromGuildBank(address _gladiatorAddress) external;
    function returnDepositFromRequestWithdrawal(address _gladiatorAddress) external;
    function getWeiBalanceInGuildBank(address _gladiatorAddress) external view returns (uint256 weiBalance);
    function getWeiAmountPendingWithdrawal(address _gladiatorAddress) external view returns (uint256 weiAmount);
    function getWeiTotalDepositsAndWithdrawals(address _gladiatorAddress) external view returns (uint256 weiTotal);
}

contract IERC20 is ERC20Interface {

    function allowance(address _owner, address _spender) public view returns (uint256);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool);
    function approve(address _spender, uint256 _value) public returns (bool);

}

contract IGuildBank is GuildBankInterface {

    function depositToGuildBank(address _gladiator) external payable;

    function withdrawFromGuildBank(address _gladiator, uint256 _amount) external;

}

contract IGladiatorUpgrades is GladiatorUpgradesInterface {

    function getGladiatorUpgrades(address _gladiator) external view returns (uint256[3] upgrades);

    function getGladiatorUpgradeCost(uint256 _id) external view returns (uint256 cost);

    function upgradeGladiator(address _gladiator, uint256 _id) external payable;

}

contract SpectatorBet is SpectatorBetInterface, Ownable {

    using SafeMath for uint256;

    struct Bet {
        uint256 amount;
        bool position;
    }

    mapping (uint256 => mapping (address => Bet)) public bets;
    mapping (uint256 => uint256) public betAmounts;
    mapping (uint256 => uint256) public rewardAmounts;
    mapping (uint256 => uint256) public payoutRates;
    mapping (uint256 => uint256) public betCounts;

    event BetPlaced(
        uint256 indexed gladiatorBattleId,
        address indexed playerAddress,
        uint256 amount,
        bool position
    );

    event RewardWithdrawn(
        uint256 indexed gladiatorBattleId,
        address indexed playerAddress,
        uint256 amount
    );

    event ReturnWithdrawn(
        uint256 indexed gladiatorBattleId,
        address indexed playerAddress,
        uint256 amount
    );

    event PayoutRateUpdated(
        uint256 indexed gladiatorBattleId,
        uint256 rate
    );

    constructor () public {
        rewardAmounts[0] = 0;
        rewardAmounts[1] = 0;
    }

    function placeBet(
        uint256 _gladiatorBattleId,
        uint256 _amount,
        bool _position
    )
        external
        payable
        onlyOwner
    {
        require(_amount > 0, "amount must be greater than zero");
        require(_position == true || _position == false, "position must be either true or false");

        Bet storage bet = bets[_gladiatorBattleId][msg.sender];

        require(bet.amount == 0, "bet has already been placed");

        bet.amount = _amount;
        bet.position = _position;

        betCounts[_gladiatorBattleId]++;

        emit BetPlaced(_gladiatorBattleId, msg.sender, _amount, _position);
    }

    function withdrawReward(
        uint256 _gladiatorBattleId
    )
        external
        onlyOwner
    {
        Bet storage bet = bets[_gladiatorBattleId][msg.sender];
        require(bet.amount > 0, "no bet was placed");

        uint256 rewardAmount = rewardAmounts[_gladiatorBattleId];
        require(rewardAmount > 0, "reward amount must be greater than zero");

        require(bet.position && rewardAmount > 0 || !bet.position && rewardAmount == 0, "cannot withdraw reward");

        bet.amount = 0;
        bet.position = false;

        rewardAmounts[_gladiatorBattleId] = 0;

        msg.sender.transfer(rewardAmount);

        emit RewardWithdrawn(_gladiatorBattleId, msg.sender, rewardAmount);
    }

    function withdrawReturn(
        uint256 _gladiatorBattleId
    )
        external
        onlyOwner
    {
        Bet storage bet = bets[_gladiatorBattleId][msg.sender];
        require(bet.amount > 0, "no bet was placed");

        uint256 returnAmount = bet.amount.sub(rewardAmounts[_gladiatorBattleId]);
        require(returnAmount > 0, "return amount must be greater than zero");

        require(!bet.position && returnAmount > 0 || bet.position && returnAmount == 0, "cannot withdraw return");

        bet.amount = 0;
        bet.position = false;

        betCounts[_gladiatorBattleId]--;

        msg.sender.transfer(returnAmount);

        emit ReturnWithdrawn(_gladiatorBattleId, msg.sender, returnAmount);
    }

    function updatePayoutRate(
        uint256 _gladiatorBattleId,
        uint256 _rate
    )
        external
        onlyOwner
    {
        require(_rate > 0, "rate must be greater than zero");

        rewardAmounts[_gladiatorBattleId] = betAmounts[_gladiatorBattleId].mul(_rate).div(1 ether);

        emit PayoutRateUpdated(_gladiatorBattleId, _rate);
    }
}

contract IGladiatorBattles is GladiatorBattlesInterface {

    function addTimeForOpponentSelectForGladiatorBattle(uint256 _gladiatorBattleId) external;

}

contract GladiatorsCore {
    using SafeMath for uint256;
    address public owner;
    mapping (address => bool) private admins;
    uint256[] private gladiatorBattles;
    uint256[] private spectatorRewards;
    bool public paused = false;
    address[] public getInternalDependencies;
    address[] public getExternalDependencies;
    address[] public setInternalDependencies;
    address[] public setExternalDependencies;
    IERC20 constant internal ERC20Contract = IERC20(0x89d57257E578Fc65ECBBBFcf12A9C964F23Bd300);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    event Paused(bool currentPausedState);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier whenNotPaused() {
        require(!paused);
        _;
    }
    modifier whenPaused() {
        require(paused);
        _;
    }
    modifier onlyAdmins() {
        require(admins[msg.sender]);
        _;
    }

    function createGladiatorBattle(
        uint256 _gladiatorId,
        uint8[2] _gladiatorAttributes,
        bool _isMale,
        uint256 _etherDeposit,
        uint16 _gladiatorClass
    )
        external payable
    {
        require(tx.origin == msg.sender, "not a human");
        require(!paused, "contract is paused");

        GladiatorsCoreInterface(getExternalDependencies[5]).createGladiatorBattle.value(msg.value)(
            msg.sender,
            _gladiatorId,
            _isMale,
            _etherDeposit,
            _gladiatorClass
        );
    }
    function requestSpectatorRewardForGladiatorBattle(uint256 _gladiatorBattleId) public whenNotPaused {
        SpectatorRewardsInterface(SpectatorRewards).requestRewardForSpectator(_gladiatorBattleId);
    }
    function unpause() onlyOwner whenPaused public {
        paused = false;
        emit Paused(false);
    }
    function matchOpponents(uint256 _gladiatorBattleId) external returns(bytes32[6]){
        bytes32[6] memory _result = [
            keccak256(abi.encodePacked("matchOpponents", _gladiatorBattleId)),
            keccak256(abi.encodePacked("matchOpponents", _gladiatorBattleId, "opponentOne")),
            keccak256(abi.encodePacked("matchOpponents", _gladiatorBattleId, "opponentTwo")),
            keccak256(abi.encodePacked("matchOpponents", _gladiatorBattleId, "opponentOneSelected")),
            keccak256(abi.encodePacked("matchOpponents", _gladiatorBattleId, "opponentTwoSelected")),
            keccak256(abi.encodePacked("matchOpponents", _gladiatorBattleId, "selected"))
        ];
        return _result;
    }
    function placeSpectatorBetOnGladiatorBattle(uint256 _gladiatorBattleId, bool _supporter, uint256 _amountToBet) external payable whenNotPaused {
        require(tx.origin == msg.sender, 'not a human');
        SpectatorRewardStorageInterface(getExternalDependencies[6]).placeSpectatorBet(_gladiatorBattleId, _supporter, _amountToBet);
    }
    function setInternalDependencies(address[] _newAddresses) public onlyOwner {
        super.setInternalDependencies(_newAddresses);

        getInternalDependencies.length = _newAddresses.length;
        getInternalDependencies[0] = _newAddresses[0];
        getInternalDependencies[1] = _newAddresses[1];
        getInternalDependencies[2] = _newAddresses[2];
        getInternalDependencies[3] = _newAddresses[3];
    }
    function updateBlockNumberOfGladiatorBattle(uint256 _gladiatorBattleId) external payable {
        require(tx.origin == msg.sender, "not a human");
        require(!paused, "contract is paused");

        GladiatorsCoreInterface(gladiatorBattles[_gladiatorBattleId]).updateBlockNumberOfGladiatorBattle(_gladiatorBattleId);
    }
    function removeSpectatorBetFromGladiatorBattle(uint256 _gladiatorBattleId) external whenNotPaused {
        SpectatorStorage(_externalDependencies[6]).removeSpectatorBet(_gladiatorBattleId, msg.sender);
    }
    function pause() onlyOwner whenNotPaused public {
        paused = true;
        emit Paused(true);
    }
    function addTimeForOpponentSelectForGladiatorBattle(uint256 _gladiatorBattleId) public whenNotPaused {
        IGladiatorBattles(getExternalDependencies[5]).addTimeForOpponentSelectForGladiatorBattle(_gladiatorBattleId);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        _validateAddress(_newOwner);
        emit OwnershipTransferred(owner, _newOwner);
        owner = _newOwner;
    }
    function _validateAddress(address _addr) internal pure {
        require(_addr != address(0), "invalid address");
    }
    function applyForGladiatorBattle(uint256 _gladiatorBattleId, uint256 _spectatorFee, uint8[2] _betChoice) public payable {
        require(tx.origin == msg.sender, "not a human");
        require(!paused, "contract is paused");

        IGuildBankInterface(getExternalDependencies()[5]).depositToGuildBank.value(msg.value)(msg.sender, msg.value);

        GladiatorsRegistryInterface(getExternalDependencies()[4]).applyForGladiatorBattle(_gladiatorBattleId, msg.sender, _spectatorFee, _betChoice, msg.value);
    }
}


// dropped 5 malformed fragment(s) from the model output
