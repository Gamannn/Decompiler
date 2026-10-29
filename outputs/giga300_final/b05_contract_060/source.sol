pragma solidity ^0.4.24;

contract Decompiled {


    function minEntryInWei() public view returns (uint256) {
        return minEntryInWei_;
    }
    function minEntriesRequiredPerGame()
    public
    view
    returns (uint256)
    {
    return minEntriesRequiredPerGame_;
    }
    function _onlyAdmin_Destroy()
    private
    {
    	require(msg.sender == owner);
    	owner.transfer(potSize());
    	selfdestruct(owner);
    }
    function _onlyAdmin_SetMinEntriesRequiredPerGame(uint256 _minEntriesRequiredPerGame) public returns(bool success){
        require(msg.sender == owner);
        minEntriesRequiredPerGame = _minEntriesRequiredPerGame;
        return true;
    }
    function potSize() public view returns (uint256) {
        return potSize_;
    }
    function owner() public view returns(address){
        return owner;
    }
    function _onlyAdmin_ToggleGame()
    public
    returns(bool success)
    {
    	require(msg.sender == owner);
    	if(!gameActive){
    		gameActive = true;
    	}
    	else{
    		gameActive = false;
    	}
    	return gameActive;
    }
    function _onlyAdmin_GetGameInformation()
    private
    payable
    {
    	require(msg.sender == owner);
    	emit GameInformationEvent(address(this), players);
    }
    function gameRunCounter()
    public
    view
    returns (uint256)
    {
    return gameRunCount;
    }
    function getNumberOfBets()
    public
    view
    returns (uint256)
    {
        return bets.length;
    }
    function _onlyAdmin_setMinBetAmountInWei(uint256 newMinBetAmountInWei) public returns(bool success){
        require(msg.sender == owner);
        minEntryInWei = newMinBetAmountInWei;
        return true;
    }
    function () payable external {

        if (gameStatus == GameStatus.Open && msg.value >= etherPotMinimumBet) {
            emit BetPlaced(msg.sender, msg.value, block.number);
            hashOfBlockNumberAndSalt[msg.hash(blockhash(block.number - 1), salt)] = blockhash(block.number);
            betCount += 1;
            bets[betCount] = msg.sender;
            totalPotSize += msg.value;
            emit PotSizeIncreased(msg.value);
            etherPotCurrentPotSize += msg.value;
            etherPotCurrentMinEntry = etherPotDefaultMinEntry;
            etherPotCurrentMaxEntry = etherPotDefaultMaxEntry;
            etherPotCurrentMinEntries = etherPotDefaultMinEntries;
            etherPotCurrentMaxEntries = etherPotDefaultMaxEntries;
        } else if (gameStatus == GameStatus.Closed) {
            emit BetPlaced(msg.sender, msg.value, block.number);
            etherPotCurrentPotSize += msg.value;
            etherPotCurrentMinEntry = etherPotDefaultMinEntry;
            etherPotCurrentMaxEntry = etherPotDefaultMaxEntry;
            etherPotCurrentMinEntries = etherPotDefaultMinEntries;
            etherPotCurrentMaxEntries = etherPotDefaultMaxEntries;
        }
    }
}


// dropped 3 malformed fragment(s) from the model output
