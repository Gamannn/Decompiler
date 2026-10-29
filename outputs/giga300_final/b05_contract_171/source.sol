pragma solidity ^0.4.24;

contract JackPot {
    uint256 constant private JACKPOT_RATIO = 10;
    uint256 constant private MIN_JACKPOT_AMOUNT = 0.1 ether;
    uint256 constant private MAX_JACKPOT_AMOUNT = 10 ether;
    uint256 constant private JACKPOT_INTERVAL_IN_SECONDS = 1 hours;
    address[] private amountOfRegisters;
    uint256 private lastRegisterTime;
    uint256 public currentJackpotInWei;
    address public ourLastWinner;
    address public ourLastJackpotWinner;
    mapping(address => bool) private winners;
    event WinnerDeclared(address winnerAddress, uint256 jackpotAmount);
    modifier isNotRegisteredYet() {
        require(winners[msg.sender] == false, "This address has been registered before.");
        _;
    }
    modifier isTimeToDeclareWinner() {
        if (now >= lastRegisterTime + JACKPOT_INTERVAL_IN_SECONDS) {
            declareWinner();
        }
        _;
    }

    function amountOfRegisters() external view returns(uint256) {
        return amountOfRegisters.length;
    }
    function () payable external isTimeToDeclareWinner isNotRegisteredYet {
        emit WinnerDeclared(msg.sender, msg.value);

        if (msg.value >= JACKPOT_RATIO * 1 ether) {
            winners[msg.sender] = true;
            amountOfRegisters.push(msg.sender);
            currentJackpotInWei += 1;
            lastRegisterTime = now + amountOfRegisters.length;
            uint256 randomIndex = uint256(keccak256(amountOfRegisters, lastRegisterTime)) % amountOfRegisters.length;
            ourLastJackpotWinner = amountOfRegisters[randomIndex];
            if (ourLastJackpotWinner != address(0x0)) {
                ourLastWinner = ourLastJackpotWinner;
                ourLastJackpotWinner.transfer(currentJackpotInWei);
                currentJackpotInWei = 0;
                emit JackPot("JackPot is hit!");
            } else {
                ourLastWinner.transfer(currentJackpotInWei);
                currentJackpotInWei = 0;
                emit WeHaveAWinner("We have a Winner!");
            }
        } else {
            msg.sender.transfer(msg.value);
            emit Failed("Failed: already joined! Send back received ether...");
        }
    }
}

