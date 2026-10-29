pragma solidity ^0.4.24;

contract CoinFlip {
    address private owner;
    address private houseAddress;
    address private lastKicker;
    address private airDroper;
    uint256 private currentValue;
    address private targetBlock;
    address private sundownGraceTargetBlock;
    uint256 private numberOfBlocksPerKick;
    bool private isGameActive;
    uint256 private currentBlockNumber;
    uint256 private getBlocksLeftInCurrentKick;
    uint256 private getCostToKick;
    uint256 private getTargetBlockNumber;
    uint256 private getNumberOfBlocksPerKick;
    mapping (address => uint256) shares;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    event onSharePulled(address indexed _address, uint256 amount);

    function isGameActive()
    public view returns(bool){
      return(currentBlockNumber < numberOfBlocksPerKick);
    }
    function getCurrentValue()
    public view returns (uint256) {

      if(isGameActive()){

        return currentValue;
      }else{
        return 0;
      }

    }
    function sundown() external {
      require(msg.sender == lastKicker && !isGameActive());
      isGameActive = true;
      currentBlockNumber = block.number + 100000;
    }
    function changeHouseAddress(address _newHouseAddress) external {
      require(msg.sender == lastKicker);
      owner = _newHouseAddress;
    }
    function getTargetBlockNumber()
    public view returns (uint256) {
      return getTargetBlockNumber;
    }
    function getLastKicker()
    public view returns (address){
      if(isGameActive()){
        return lastKicker;
      }else{
        return address(0);
      }
    }
    function changeAirDroper(address _newAirDroper) external {
        require(msg.sender == lastKicker);
        airDroper = _newAirDroper;
    }
    function getGameIndex()
    public view returns (uint256) {
      return getTargetBlockNumber;
    }
    function clear() external {

      if(isGameActive && currentBlockNumber != 0 && currentBlockNumber < block.number){
        owner.transfer(address(this).balance);
      }

    }
    function changeGameParameters( uint256 _numberOfBlocksPerKick, uint256 _getCostToKick ) external onlyOwner {
      numberOfBlocksPerKick = _numberOfBlocksPerKick;
      getCostToKick = _getCostToKick;
    }
    function getCurrentBlockNumber()
    public view returns (uint256) {
      return block.number;
    }
    function getSundownGraceTargetBlock()
    public view returns (address) {
      return sundownGraceTargetBlock;
    }
    function getBlocksLeftInCurrentKick()
    public view returns (uint256) {

      if(numberOfBlocksPerKick < block.number){
        return 0;
      }else{
        return numberOfBlocksPerKick - block.number;
      }

    }
    function kickTheCoin()
    public
    payable
    {
    	require(isGameActive);

    	require(msg.value == getCostToKick);

    	if(hasWinner())
    	{

    		pullShares();
    		clear();

    	}

    	currentValue += msg.value;
    	kickTheCoinHelper();
    	lastKicker = msg.sender;
    	getTargetBlockNumber = block.number + numberOfBlocksPerKick;
    	emit KickTheCoinEvent(currentValue, lastKicker, getTargetBlockNumber, getNumberOfBlocksPerKick);
    }
    function kickTheCoinHelper()
    internal
    {
    	uint256 valueToSend = currentValue / 100;
    	address winner = targetBlock;
    	shares[winner] += valueToSend;
    	if(valueToSend > 0)
    	{
    		emit WinnerSharePulled(winner, valueToSend);
    	}
    }
    function withdrawShares() external {

      if(hasWinner()){

        pullShares(lastKicker);

        clear();

      } else {

        pullShares(msg.sender);

      }

    }
    function checkShares(address _address) public view returns (uint256) {
      return shares[_address];
    }
    function hasWinner()
    public
    view
    returns(bool)
    {
      if(getNumberOfBlocksPerKick > 0){
        return gameIsSundown();
      }else{
        return false;
      }
    }
    function getCostToKick()
    public view returns (uint256) {
      return getCostToKick;
    }
    function changeOwner(address newOwner) external onlyOwner {
      owner = newOwner;
    }
    function gameIsSundown()
    public
    view
    returns(bool)
    {
    return isGameActive;
    }
    function airDrop(address _to) external payable {
        require(msg.sender == airDroper);

        _to.transfer(1);

        if(msg.value > 1){
            msg.sender.transfer(msg.value - 1);
        }
    }
    function getNumberOfBlocksPerKick()
    public view returns (uint256) {
      return getNumberOfBlocksPerKick;
    }
    function pullShares(address _address) external {

      if(shares[_address] == 0){
        return;
      }

      uint256 shareAmount = shares[_address];
      shares[_address] = 0;
      _address.transfer(shareAmount);

      emit onSharePulled(_address, shareAmount);
    }
    function sunrise()
    public {

      require(msg.sender == lastKicker && !isGameActive());
      isGameActive = false;
      currentBlockNumber = 0;
    }
}

