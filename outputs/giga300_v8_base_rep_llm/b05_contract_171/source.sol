pragma solidity ^0.4.24;

contract JackPot {
    uint constant JACKPOT_PRIZE_IN_WEI = 1 ether;
    uint constant JACKPOT_WINNING_CHANCE = 100;
    uint constant JACKPOT_REWARD_PERCENT = 10;
    uint constant MIN_AMOUNT_TO_REGISTER = 0.01 ether;
    uint constant MAX_AMOUNT_TO_REGISTER = 0.1 ether;
    uint constant JACKPOT_INTERVAL_IN_SECONDS = 1 hours;
    uint private lastJackpotTime;
    uint private jackpotPrizeInWei;
    uint private jackpotRewardPercent;
    uint private jackpotWinningChance;
    address[] public amountOfRegisters;
    address public ourLastWinner;
    address public ourLastJackpotWinner;
    mapping(address => bool) private isRegistered;
    event WinnerFound(
        address winner,
        uint prizeAmountInWei,
        uint winningNumber
    );
    modifier onlyHuman() {
        require(isRegistered[msg.sender]);
        _;
    }

    function currentJackpotInWei()
    external
    view
    returns(uint)
    {
        return jackpotPrizeInWei;
    }
}


// dropped 1 malformed fragment(s) from the model output
