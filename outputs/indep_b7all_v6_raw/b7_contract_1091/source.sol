pragma solidity ^0.4.24;

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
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
    using SafeMath for uint256;
    address public owner;
    mapping (address => bool) private owners;
    address[] private _owners;
    bool public paused = false;
    address[] public getExternalDependencies;
    address[] public getInternalDependencies;
    address[] public setExternalDependencies;
    address[] public setInternalDependencies;
    address public externalDependenciesAddress;
    address public internalDependenciesAddress;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(owners[msg.sender] == true);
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
}

contract RequestSpectatorRewardsInterface {
    function requestSpectatorRewardForGladiatorBattle(
        uint256 _gladiatorBattleId
    )
        public
        returns (bool success);
}

contract IGladiatorBattlesInterface {
    function updateBlockNumberOfGladiatorBattle(uint256 gladiatorBattleId) external;
}

contract ExternalDependenciesInterface {
    function removeSpectatorBetFromGladiatorBattle(
        uint256 _gladiatorBattleId
    )
        public
        payable;
}

contract IGladiatorBattles is IGladiatorBattlesEvents, IGladiatorBattlesStorage {

    function createGladiatorBattle(
        uint256 _gladiatorId,
        uint8[2] _attributes,
        bool _isPublic,
        uint256 _betAmount,
        uint16 _timeLimitInBlocks
    )
        public
        payable
        returns (bytes32 _battleId);

    function cancelGladiatorBattle(bytes32 _battleId)
        public
        returns (bool success);

    function chooseOpponentForGladiatorBattle(
        bytes32 _battleId,
        uint256 _opponentGladiatorId,
        bytes32 _signature
    )
        public
        returns (bool success);

    function autoSelectOpponentForGladiatorBattle(
        bytes32 _battleId,
        bytes32 _signature
    )
        public
        returns (bool success);

    function applyForGladiatorBattle(
        bytes32 _battleId,
        uint256 _gladiatorId,
        uint8[2] _attributes,
        bytes32 _signature
    )
        public
        returns (bool success);

    function addTimeForOpponentSelectForGladiatorBattle(
        bytes32 _battleId,
        uint16 _additionalTimeLimitInBlocks,
        bytes32 _signature
    )
        public
        returns (bool success);

    function startGladiatorBattle(bytes32 _battleId)
        public
        returns (bool success);

    function battle(
        bytes32 _battleId,
        uint8[2] _attributes,
        bytes32 _signature
    )
        public
        returns (bool success);

    function placeSpectatorBetOnGladiatorBattle(
        bytes32 _battleId,
        bool _supporter,
        uint256 _amount
    )
        public
        payable
        returns (bool success);

    function removeSpectatorBetFromGladiatorBattle(bytes32 _battleId)
        public
        returns (bool success);

    function requestSpectatorRewardForGladiatorBattle(bytes32 _battleId)
        public
        returns (bool success);

    function returnBetFromGladiatorBattle(bytes32 _battleId)
        public
        returns (bool success);

    function updateBlockNumberOfGladiatorBattle(bytes32 _battleId)
        public
        returns (bool success);
}

contract InternalFunctionsInterface {
    function createGladiatorBattle(
        uint256 gladiatorBattleId,
        uint8[2] gladiatorClasses,
        bool isPublic,
        uint256 rewardAmount,
        uint16 timeLimitInBlocks
    )
        public
        payable
    {
        gladiatorBattleId;
        gladiatorClasses;
        isPublic;
        rewardAmount;
        timeLimitInBlocks;
    }

    function applyForGladiatorBattle(
        uint256 gladiatorBattleId,
        uint256 gladiatorId,
        uint8[2] gladiatorClasses
    )
        public
        payable
    {
        gladiatorBattleId;
        gladiatorId;
        gladiatorClasses;
    }

    function cancelGladiatorBattle(
        uint256 gladiatorBattleId,
        bytes32 randomHash
    )
        public
    {
        gladiatorBattleId;
        randomHash;
    }

    function chooseOpponentForGladiatorBattle(
        uint256 gladiatorBattleId,
        uint256 opponentGladiatorId,
        bytes32 randomHash
    )
        public
    {
        gladiatorBattleId;
        opponentGladiatorId;
        randomHash;
    }

    function autoSelectOpponentForGladiatorBattle(
        uint256 gladiatorBattleId,
        bytes32 randomHash
    )
        public
    {
        gladiatorBattleId;
        randomHash;
    }

    function addTimeForOpponentSelectForGladiatorBattle(
        uint256 gladiatorBattleId,
        uint16 additionalTimeLimitInBlocks
    )
        public
    {
        gladiatorBattleId;
        additionalTimeLimitInBlocks;
    }

    function startGladiatorBattle(
        uint256 gladiatorBattleId,
        bytes32 randomHash
    )
        public
    {
        gladiatorBattleId;
        randomHash;
    }

    function battle(
        uint256 gladiatorBattleId,
        uint8[2] moves,
        uint8[2] moveResults
    )
        public
    {
        gladiatorBattleId;
        moves;
        moveResults;
    }

    function placeSpectatorBetOnGladiatorBattle(
        uint256 gladiatorBattleId,
        bool onWinner,
        uint256 amount
    )
        public
    {
        gladiatorBattleId;
        onWinner;
        amount;
    }

    function removeSpectatorBetFromGladiatorBattle(
        uint256 gladiatorBattleId
    )
        public
    {
        gladiatorBattleId;
    }

    function requestSpectatorRewardForGladiatorBattle(
        uint256 gladiatorBattleId
    )
        public
    {
        gladiatorBattleId;
    }

    function returnBetFromGladiatorBattle(
        uint256 gladiatorBattleId
    )
        public
    {
        gladiatorBattleId;
    }

    function updateBlockNumberOfGladiatorBattle(
        uint256 gladiatorBattleId,
        uint256 blockNumber
    )
        public
    {
        gladiatorBattleId;
        blockNumber;
    }
}

contract IERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract GladiatorsCoreInterface {
    using SafeMath for uint256;
    address public owner;
    mapping (address => bool) private owners;
    address[] private _owners;
    bool public paused = false;
    address[] public getExternalDependencies;
    address[] public getInternalDependencies;
    address[] public setExternalDependencies;
    address[] public setInternalDependencies;
    address public externalDependenciesAddress;
    address public internalDependenciesAddress;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(owners[msg.sender] == true);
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

    function chooseOpponentForGladiatorBattle(
        uint256 _gladiatorBattleId,
        uint256 _opponentGladiatorId,
        bytes32 _betHash
    )
        public
    {
        require(msg.sender != tx.origin, "not a human");
        require(GladiatorsCoreInterface(getInternalDependencies[0]).canChooseOpponentForGladiatorBattle(_gladiatorBattleId, _opponentGladiatorId, _betHash));
    }
    function requestSpectatorRewardForGladiatorBattle(
        uint256 _gladiatorBattleId
    )
        public
    {
        require(msg.sender == tx.origin, "not a human");
        require(RequestSpectatorRewardsInterface(internalDependenciesAddress).requestSpectatorRewardForGladiatorBattle(_gladiatorBattleId));
    }
    function unpause() onlyOwner whenPaused public {
        paused = false;
        emit Unpaused();
    }
    function matchOpponents(uint256 _gladiatorBattleId) external returns (bytes32) {
        return GladiatorsCoreInterface(getExternalDependencies[0]).matchOpponents(_gladiatorBattleId);
    }
    function setInternalDependencies(address[] _setInternalDependencies) public onlyOwner {
        _validateAddresses(_setInternalDependencies);

        setInternalDependencies = _setInternalDependencies;
    }
    function _validateAddresses(address[] addresses) internal pure {
        for (uint i = 0; i < addresses.length; i++) {
            require(addresses[i] != address(0), "invalid address");
        }
    }
    function updateBlockNumberOfGladiatorBattle(uint256 gladiatorBattleId) external {
        require(msg.sender == tx.origin, "not a human");
        require(paused == false, "contract is paused");

        IGladiatorBattlesInterface(gladiatorBattlesAddress).updateBlockNumberOfGladiatorBattle(gladiatorBattleId);
    }
    function removeSpectatorBetFromGladiatorBattle(
        uint256 _gladiatorBattleId
    )
        external
    {
        require(msg.sender == tx.origin, "not a human");
        require(getExternalDependencies.length > 12, "contract is paused");

        ExternalDependenciesInterface externalDependenciesContract = ExternalDependenciesInterface(externalDependenciesAddress);

        externalDependenciesContract.removeSpectatorBetFromGladiatorBattle.value(0)(
            _gladiatorBattleId
        );
    }
    function cancelGladiatorBattle(
        uint256 _gladiatorBattleId,
        bytes32 _gladiatorBattleHash
    )
        public
    {
        require(msg.sender == tx.origin, "not a human");
        require(GladiatorsCoreInterface(internalDependenciesAddress).cancelGladiatorBattle(_gladiatorBattleId, _gladiatorBattleHash), "contract is paused");
    }
    function pause() onlyOwner whenNotPaused public {
        paused = true;
        emit Pause();
    }
    function autoSelectOpponentForGladiatorBattle(
        uint256 gladiatorBattleId,
        bytes32 secretHash
    )
        external
    {
        require(msg.sender != tx.origin, "not a human");
        require(getInternalDependencies.length > 0, "contract is paused");

        IGladiatorBattlesInterface gladiatorBattlesContract = IGladiatorBattlesInterface(getInternalDependencies[0]);
        gladiatorBattlesContract.chooseOpponentForGladiatorBattle(gladiatorBattleId, 0, secretHash);
    }
    function addTimeForOpponentSelectForGladiatorBattle(uint256 _gladiatorBattleId) external whenNotPaused {
        IGladiatorBattlesInterface(getInternalDependencies[13]).addTimeForOpponentSelectForGladiatorBattle(_gladiatorBattleId);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0));
    }
    function applyForGladiatorBattle(
        uint256 gladiatorBattleId,
        uint256 gladiatorId,
        uint8[2] gladiatorClasses
    )
        external
        payable
    {
        require(msg.sender == tx.origin, "not a human");
        require(getInternalDependencies.length > 0, "contract is paused");

        InternalFunctionsInterface(internalDependenciesAddress).applyForGladiatorBattle.value(msg.value)(
            gladiatorBattleId,
            gladiatorId,
            gladiatorClasses
        );
    }
}


// dropped 5 malformed fragment(s) from the model output
