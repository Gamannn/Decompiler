pragma solidity ^0.4.18;

contract CoinFlip {
    address owner;
    address houseAddress;
    address airDroperAddress;
    address lastKicker;
    uint currentBlockNumber;
    address targetBlockAddress;
    address sundownGraceTargetBlockAddress;
    uint targetBlockNumber;
    uint numberOfBlocksPerKick;
    uint costToKick;
    bool isGameActive;
    uint currentValue;
    uint sundownGraceTargetBlock;
    uint getNumberOfBlocksPerKick;
    uint getCostToKick;
    uint getTargetBlockNumber;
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
        require(msg.sender == airDroperAddress);
        _;
    }

    function isGameActive() public view returns(bool) {
        return numberOfBlocksPerKick >= block.number;
    }
    function getCurrentValue() public view returns(uint) {
        if(isGameActive()) {
            return currentValue;
        } else {
            return 0;
        }
    }
    function sundown() public onlyHouse {
        if(!isGameActive()) {
            revert();
        }

        isGameActive = false;
        sundownGraceTargetBlock = block.number + 100000;
    }
    function changeHouseAddress(address newHouseAddress) public onlyHouse {
        if(!isGameActive()) {
            revert();
        }

        houseAddress = newHouseAddress;
    }
    function getLastKicker() public view returns (address){
        if(isGameActive()){
            return lastKicker;
        }else{
            return 0x0;
        }
    }
    function changeAirDroper(address newAirDroperAddress) external onlyHouse(){
        airDroperAddress = newAirDroperAddress;
    }
    function getGameIndex() public view returns (uint){
        return getNumberOfBlocksPerKick();
    }
    function clear() external {
        if(isGameActive() && currentValue != 0 && currentBlockNumber < sundownGraceTargetBlock){
            owner.transfer(this.balance);
        }
    }
    function changeGameParameters(
        uint _numberOfBlocksPerKick,
        uint _costToKick
    )
    public
    onlyHouse
    {
        if (!isGameActive()) {
            revert();
        }

        numberOfBlocksPerKick = _numberOfBlocksPerKick;
        costToKick = _costToKick;
    }
    function kickTheCoin() payable public {
        require(isGameActive);
        require(msg.value == costToKick);

        if(hasWinner()) {
            payOut();
            reset();
        }

        currentBlockNumber += 1;
        updateGame();

        lastKicker = msg.sender;
        targetBlockNumber = block.number + numberOfBlocksPerKick;

        emit KickTheCoinEvent(currentValue, lastKicker, targetBlockNumber);
    }
    function payOut() internal {
        int payout = currentValue;
        currentValue = 0;

        shares[lastKicker] += uint(payout);

        if(payout > 0) {
            emit PayoutEvent(lastKicker, currentValue);
        }
    }
    function reset() internal {
        currentValue += 1;
        updateGame();
        lastKicker = address(0);
        targetBlockAddress = address(0);
        currentBlockNumber = 0;
    }
    function updateGame() internal {

        if(getNumberOfBlocksPerKick() <= 0) {
            return;
        }

        if(gameIsSundown()) {
            sundown();
        } else {
            sunrise();
        }
    }
    function withdrawShares() external {

        if(hasWinner()) {
            payWinner();
            resetGame();
        }

        pullShares(msg.sender);

    }
    function payWinner() internal {
        uint winnings = currentValue;
        currentValue = 0;

        shares[lastKicker] += winnings;

        if(winnings > 0) {
            SharePaid(lastKicker, currentValue, winnings);
        }
    }
    function resetGame() internal {
        getNumberOfBlocksPerKick++;
        costToKick = 0;
        currentValue = 0;
        currentBlockNumber = 0;
        targetBlockAddress = address(0);
        sundownGraceTargetBlockAddress = address(0);
        lastKicker = address(0);
    }
    function pullShares(address beneficiary) internal {
        uint amount = shares[beneficiary];

        if(amount == 0) return;

        shares[beneficiary] = 0;

        beneficiary.transfer(amount);

        ShareWithdrawn(beneficiary, amount);
    }
    function checkShares(address _owner) public view returns (uint) {
        return shares[_owner];
    }
    function hasWinner() public view returns (bool) {
        if (currentValue > 0) {
            return !gameIsSundown();
        } else {
            return false;
        }
    }
    function getCostToKick() public view returns (uint) {
        return costToKick;
    }
    function changeOwner(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function airDrop(address beneficiary) external payable onlyAirDroper {
        beneficiary.transfer(1);

        if (msg.value > 1) {
            msg.sender.transfer(msg.value - 1);
        }
    }
    function sunrise() external onlyAirDroper {
        require(gameIsSundown());
        isGameActive = false;
        currentValue = 0;
    }
}

