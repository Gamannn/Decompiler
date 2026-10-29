pragma solidity ^0.4.23;

contract OpenAndWinEtherPotGame {
    address public owner;
    uint private latestBlockNumber;
    bytes32 private cumulativeHash;
    address[] private bets;
    mapping(address => uint256) winners;
    uint256 ownerShare = 10;
    uint256 winnerShare = 90;
    bool splitAllowed = true;
    uint256 public gameRunCounter = 0;
    uint256 incremental = 1;
    uint256 public minEntriesRequiredPerGame = 3;
    uint256 playerCount = 0;
    uint256 public potSize;
    bool autoDistributeWinning = true;
    bool autoWithdrawWinner = true;
    bool isRunning = true;
    uint256 public minEntryInWei = (1/100) * 1e18;
    event betPlaced(address thePersonWhoBet, uint moneyInWei, uint blockNumber );
    event betStarted(address thePersonWhoBet, uint moneyInWei );
    event betAccepted(address thePersonWhoBet, uint moneyInWei, uint blockNumber );
    event betNotPlaced(address thePersonWhoBet, uint moneyInWei, uint blockNumber );
    event startWinnerDraw(uint256 randomInt, address winner, uint blockNumber , uint256 amountWonByThisWinner );
    event amountWonByOwner(address ownerWithdrawer,  uint256 amount);
    event amountWonByWinner(address winnerWithdrawer,  uint256 amount);
    event startWithDraw(address withdrawer,  uint256 amount);
    event successWithDraw(address withdrawer,  uint256 amount);
    event rollbackWithDraw(address withdrawer,  uint256 amount);
    event showParticipants(address[] thePersons);
    event showBetNumber(uint256 betNumber, address better);
    event calledConstructor(uint block, address owner);
    event successDrawWinner(bool successFlag );
    event notReadyDrawWinner(bool errorFlag );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function _onlyAdmin_Destroy() onlyOwner public {
    	uint256 potAmount =  potSize;
    	owner.transfer(potAmount);
    	selfdestruct(owner);
    }
    function _onlyAdmin_SetMinEntriesRequiredPerGame(uint256 entries) public onlyOwner returns (bool) {

        minEntriesRequiredPerGame = entries;
        return true;
    }
    function _onlyAdmin_ToggleGame() public onlyOwner returns (bool) {

        if( isRunning == false ) {
    isRunning = true;
     }else {
    isRunning = false;
     }

        return isRunning;
     }
    function _onlyAdmin_GetGameInformation() public onlyOwner returns (address[]) {
       emit showParticipants(bets);
    return bets;
    }
    function getNumberOfBets() public view returns (uint256) {
        return bets.length;
    }
    function _onlyAdmin_setMinBetAmountInWei(uint256 amount) public onlyOwner returns (bool) {

        minEntryInWei = amount ;
        return true;
    }
    function placeBet() public payable returns (bool) {

    if( isRunning == true ) {

    	uint _wei = msg.value;

    	emit betStarted(msg.sender , msg.value);

    	assert(_wei >= minEntryInWei);
    	cumulativeHash = keccak256(abi.encodePacked(blockhash(latestBlockNumber), cumulativeHash));

    	emit betPlaced(msg.sender , msg.value , block.number);

    	latestBlockNumber = block.number;
    	bets.push(msg.sender);

    	emit betAccepted(msg.sender , msg.value , block.number);

    	potSize = potSize + msg.value;
    }else {

    	emit betNotPlaced(msg.sender , msg.value , block.number);
    }

    if( autoWithdrawWinner == true ) {

    	if( bets.length >= minEntriesRequiredPerGame ) {
    		bool successDrawWinnerFlag = drawAutoWinner();
    		emit successDrawWinner(successDrawWinnerFlag);
    		gameRunCounter = gameRunCounter + incremental;
    	}else {
    	    emit notReadyDrawWinner(false);
    	}
    }
          return true;
      }
    function drawAutoWinner() private returns (bool) {

    bool boolSuccessFlag = false;

    assert( bets.length >= minEntriesRequiredPerGame );

    latestBlockNumber = block.number;

    bytes32 _finalHash = keccak256(abi.encodePacked(blockhash(latestBlockNumber-1), cumulativeHash));

    uint256 _randomInt = uint256(_finalHash) % bets.length;

    address _winner = bets[_randomInt];

    uint256 amountWon = potSize ;

    uint256 ownerAmt = amountWon * ownerShare /100 ;

    uint256 winnerAmt = amountWon * winnerShare / 100 ;

    if( splitAllowed == true ) {

        emit startWinnerDraw(_randomInt, _winner, latestBlockNumber , winnerAmt );
    	winners[_winner] = winnerAmt;
    	owner.transfer(ownerAmt);
    	emit amountWonByOwner(owner, ownerAmt);

    	if( autoDistributeWinning == true ) {

    		winners[_winner] = 0;

    		if( _winner.send(winnerAmt)) {
    		   emit successWithDraw(_winner, winnerAmt);
    		   emit amountWonByWinner(_winner, winnerAmt);

    		}
    		else {
    		  winners[_winner] = winnerAmt;
    		  emit rollbackWithDraw(_winner, winnerAmt);

    		}
    	}

    } else {

        emit startWinnerDraw(_randomInt, _winner, latestBlockNumber , amountWon );
    	winners[_winner] = amountWon;

    	if( autoDistributeWinning == true ) {

    		winners[_winner] = 0;

    		if( _winner.send(amountWon)) {
    		   emit successWithDraw(_winner, amountWon);
    		   emit amountWonByWinner(_winner, amountWon);
    		}
    		else {
    		  winners[_winner] = amountWon;
    		  emit rollbackWithDraw(_winner, amountWon);
    		}
    	}
    }

          cumulativeHash = bytes32(0);
          delete bets;

    potSize = 0;

    boolSuccessFlag = true;

          return boolSuccessFlag;
      }
    function () public payable {

      if( isRunning == true ) {

    	uint _wei = msg.value;

    	emit betStarted(msg.sender , msg.value);

    	assert(_wei >= minEntryInWei);
    	cumulativeHash = keccak256(abi.encodePacked(blockhash(latestBlockNumber), cumulativeHash));

    	emit betPlaced(msg.sender , msg.value , block.number);

    	latestBlockNumber = block.number;
    	bets.push(msg.sender);

    	emit betAccepted(msg.sender , msg.value , block.number);

    	potSize = potSize + msg.value;
    }else {

    	emit betNotPlaced(msg.sender , msg.value , block.number);
    }

    if( autoWithdrawWinner == true ) {

    	if( bets.length >= minEntriesRequiredPerGame ) {
    		bool successDrawWinnerFlag = drawAutoWinner();
    		emit successDrawWinner(successDrawWinnerFlag);
    		gameRunCounter = gameRunCounter + incremental;
    	}else {
    	    emit notReadyDrawWinner(false);
    	}
    }

      }
}

