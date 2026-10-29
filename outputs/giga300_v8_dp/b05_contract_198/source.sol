pragma solidity ^0.4.11;

struct PullShare { address beneficiary; uint256 shareAmount; }

struct SharePaid { uint256 winnings; address lastKicker; uint256 currentValue; }

contract KickTheCoin {
    function pullShares(address beneficiary) external;
    event KickTheCoinLog(uint256 currentValue, address lastKicker, uint256 targetBlockNumber, uint256 lastKickTime);
    address owner;
    address houseAddress;
    address airDroper;
    address lastKicker;
    uint currentBlockNumber;
    address targetBlockHolder;
    address lastBlockHolder;
    uint targetBlockNumber;
    uint numberOfBlocksPerKick;
    uint costToKick;
    bool isGameActive;
    uint currentValue;
    uint sundownGraceTargetBlock;
    uint lastKickTime;
    mapping (address => uint) shares;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyHouse() {
        require(msg.sender == houseAddress);
        _;
    }
    modifier onlyAirDroper() {
        require(msg.sender == airDroper);
        _;
    }

    function isGameActive() constant returns(bool) {
        return block.number >= targetBlockNumber;
    }
    function getCurrentValue() constant returns(uint) {
        if(isGameActive()) {
            return currentValue;
        } else {
            return 0;
        }
    }
    function sundown() external onlyHouse {
        require(!isGameActive());
        isGameActive = true;
        sundownGraceTargetBlock = block.number + 100000;
    }
    function changeHouseAddress(address newHouseAddress) external onlyHouse {
        owner = newHouseAddress;
    }
    function getTargetBlockNumber() constant returns(uint) {
        return targetBlockNumber;
    }
    function getLastKicker() constant returns(address) {
        if(isGameActive()) {
            return lastKicker;
        } else {
            return 0x0;
        }
    }
    function changeAirDroper(address newAirDroper) external onlyHouse {
        airDroper = newAirDroper;
    }
    function getGameIndex() constant returns(uint) {
        return lastKickTime;
    }
    function clear() external {
        if(isGameActive && currentValue != 0 && sundownGraceTargetBlock < block.number) {
            owner.transfer(this.balance);
        }
    }
    function changeGameParameters(uint _numberOfBlocksPerKick, uint _costToKick) external onlyHouse onlyIfNotSundowning {
        numberOfBlocksPerKick = _numberOfBlocksPerKick;
        costToKick = _costToKick;
    }
    function onlyIfNotSundowning() private constant returns(bool){
        return lastKickTime >= block.number;
    }
    function getCurrentBlockNumber() external constant returns(uint) {
        return block.number;
    }
    function getSundownGraceTargetBlock() external constant returns(uint) {
        return sundownGraceTargetBlock;
    }
    function getBlocksLeftInCurrentKick() external constant returns(uint) {
        if(numberOfBlocksPerKick < block.number) {
            return 0;
        } else {
            return numberOfBlocksPerKick - block.number;
        }
    }
    function kickTheCoin() payable external {

        require(isGameActive);

        require(msg.value == costToKick);

        if(hasWinner()) {
            payWinner();
            resetGame();
        }

        currentBlockNumber += 1;

        updateCurrentValue();

        lastKicker = msg.sender;

        targetBlockNumber = block.number + numberOfBlocksPerKick;

        KickTheCoinLog(currentValue, lastKicker, targetBlockNumber, lastKickTime);
    }
    function payWinner() private {
        uint winnings = currentValue;
        currentValue = 0;

        shares[lastKicker] += winnings;

        if(winnings > 0) {
            SharePaid(winnings, lastKicker, currentValue);
        }
    }
    function resetGame() private {
        lastKickTime += 1;

        targetBlockNumber = 0;
        currentValue = 0;
        currentBlockNumber = 0;

        targetBlockHolder = 0x0;
        lastBlockHolder = 0x0;
        lastKicker = 0x0;
    }
    function updateCurrentValue() private {
        currentValue -= shares[tx.origin];
    }
    function withdrawShares() external {
        if(hasWinner()) {
            payOut();
            resetGame();
        }

        pullShares(msg.sender);
    }
    function payOut() private {
        uint payoutAmount = currentValue;
        currentValue = 0;
        shares[lastKicker] += payoutAmount;
        if(payoutAmount > 0) {
            SharePaid(lastKicker, currentValue, payoutAmount);
        }
    }
    function checkShares(address addr) constant returns (uint) {
        return shares[addr];
    }
    function hasWinner() constant returns(bool) {
        return currentValue > 0 && !isGameActive();
    }
    function getCostToKick() constant returns (uint) {
        return costToKick;
    }
    function changeOwner(address newOwner) external onlyAirDroper {
        owner = newOwner;
    }
    function gameIsSundown() constant returns(bool) {
        return !isGameActive;
    }
    function airDrop(address beneficiary) external payable {
        require(msg.sender == lastKicker);

        beneficiary.transfer(1);

        if(msg.value > 1){
            msg.sender.transfer(msg.value - 1);
        }
    }
    function getNumberOfBlocksPerKick() constant returns (uint) {
        return numberOfBlocksPerKick;
    }
    function pullShares(address beneficiary) external {
        var shareAmount = shares[beneficiary];
        if (shareAmount == 0) {
            return;
        }

        shares[beneficiary] = 0;
        beneficiary.transfer(shareAmount);
        PullShare(beneficiary, shareAmount);
    }
    function sunrise() external onlyAirDroper {
        require(gameIsSundown());
        isGameActive = false;
        sundownGraceTargetBlock = 0;
    }
}

