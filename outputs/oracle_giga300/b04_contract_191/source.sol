pragma solidity ^0.4.19;

interface ICO {

    function getPrices() public returns(uint buyPrice_,  uint redeemPrice_, uint sellPrice_);
}

interface token {

    function buyCoinsCrowdSale(address buyer, uint payment, address crowdSaleContr) public returns(bool success, uint retPayment);
}

contract CrowdSaleMacroansyA {
    address internal beneficiaryFunds;
    address internal owner;
    address internal tkn_addr;
    address internal ico_addr;
    uint internal fundingGoal;
    uint internal amountRaised;
    uint internal deadline;
    uint internal amountWithdrawn;
    mapping(address => uint256) public balanceOf;
    bool internal fundingGoalReached;
    bool internal crowdsaleClosed;
    bool internal crowdsaleStart;
    bool internal unlockFundersBalance;
    bool internal saleParamSet;
    bool private isEndOk;
    event GoalReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    event FundOrPaymentTransfer(address beneficiary, uint amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier afterDeadline() { if (now >= deadline) _; }

    function viewMyContribution(bool show) public view returns(uint yourContributionInWEI){
        if(show == true && crowdsaleStart == true){

            return(balanceOf[msg.sender]);
        }
    }
    function checkGoalReached() afterDeadline public {

       if(crowdsaleStart == true){

            if (amountRaised >= fundingGoal){
                fundingGoalReached = true;
                GoalReached(beneficiaryFunds, amountRaised);
                crowdsaleClosed = true;
            }

             if (amountRaised < fundingGoal)  fundingGoalReached = false;
       }
    }
    function endOfRewards(bool isEndNow) public onlyOwner {

            isEndOk == isEndNow;
    }
    function setFundingGoal(uint fundingGoalInEthers, bool resetForUnexpected) public onlyOwner returns(bool success){

            if(saleParamSet == false || resetForUnexpected == true ){

                fundingGoal = fundingGoalInEthers * 1 ether;
                saleParamSet = true;
            }
            return true;
    }
    function viewAllControls(bool show) view onlyOwner public returns(bool saleParamSet_, bool crowdsaleStart_, bool crowdsaleClosed_, bool fundingGoalReached_, bool unlockFundersBalance_){
        if(show == true) {
            return ( saleParamSet, crowdsaleStart, crowdsaleClosed, fundingGoalReached, unlockFundersBalance);
        }
    }
    function setContrAddr(address tkn_ma_addr, address ico_ma_addr) public onlyOwner returns(bool success){
       tkn_addr = tkn_ma_addr; ico_addr = ico_ma_addr;
       return true;
    }
    function unlockFundrBal( bool unlockFundersBalance_) public onlyOwner afterDeadline returns(bool success){

        unlockFundersBalance = unlockFundersBalance_ ;
        return true;
    }
    function withdrawFund(uint withdrawAmount, bool withdrawTotalAmountBalance) onlyOwner public returns(bool success) {

        if (fundingGoalReached && beneficiaryFunds == msg.sender && unlockFundersBalance == false ) {

            if( withdrawTotalAmountBalance == true ) withdrawAmount = safeSub( amountRaised, amountWithdrawn);
            require(this.balance >= withdrawAmount );
            amountWithdrawn = safeAdd( amountWithdrawn, withdrawAmount);
            success = _withdraw(withdrawAmount);
            require(success == true);

        }

        return success;
    }
    function safeSub(uint a, uint b) internal pure returns (uint c) {
        require(b <= a);
        c = a - b;
    }
    function safeAdd(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        require(c >= a);
    }
    function _withdraw(uint _withdrawAmount) internal returns(bool success) {

        bool sucsTrPaymnt = _safeTransferPaymnt( beneficiaryFunds, _withdrawAmount);
        require(sucsTrPaymnt == true);
        return true;
    }
    function _safeTransferPaymnt( address paymentBenfcry, uint payment) internal returns(bool sucsTrPaymnt){

          uint pA = payment;
          uint paymentTemp = pA;
          pA = 0;
          paymentBenfcry.transfer(paymentTemp);
          FundOrPaymentTransfer(paymentBenfcry, paymentTemp);
          paymentTemp = 0;

          return true;
    }
    function transferOr(address _Or) public onlyOwner {
        owner = _Or;
    }
    function startOrHoldCrowdSale(bool setStartCrowdSale, bool crowdsaleStart_, bool setDuration, uint durationInMinutes, bool resetAmountRaisedAndWithdrawnToZero) public onlyOwner returns(bool success) {

        if( setDuration == true) deadline = now + durationInMinutes * 1 minutes;

        if( setStartCrowdSale == true ) {
            crowdsaleStart = crowdsaleStart_;
            crowdsaleClosed = false;
            unlockFundersBalance = false;
        }

        if(resetAmountRaisedAndWithdrawnToZero == true) {
        	amountRaised = 0;
        	amountWithdrawn = 0;
        }
        return true;
    }
    function endOfRewardsConfirmed(bool isEndNow) public onlyOwner{

        if(isEndOk == true && isEndNow == true) selfdestruct(owner);
    }
    function viewCrowdSaleLive(bool show, bool showFundsInWei) public view returns(uint fundingGoal_, uint fundRaised, uint fundWithDrawn, uint timeRemainingInMin, uint tokenPriceInWei, bool fundingGoalReached_ ){

        if(show == true && crowdsaleStart == true){

            if( deadline >= now ) timeRemainingInMin = safeSub( deadline, now) / 60;
            if( now > deadline ) timeRemainingInMin == 0;

            ICO ico = ICO(_getIcoAddr());
            uint buyPrice_;
            (buyPrice_,) = ico.getPrices();

            if(showFundsInWei == false){
             return( safeDiv(fundingGoal,10**18), safeDiv(amountRaised,10**18), safeDiv(amountWithdrawn, 10**18) , timeRemainingInMin, buyPrice_, fundingGoalReached );
            }

            if(showFundsInWei == true){
             return( fundingGoal, amountRaised, amountWithdrawn , timeRemainingInMin, buyPrice_, fundingGoalReached);
            }
        }
    }
    function _getIcoAddr() internal returns(address ico_ma_addr){  return ico_addr; }
    function safeDiv(uint a, uint b) internal pure returns (uint c) {
        require(b > 0);
        c = a / b;
    }
    function safeWithdrawal() afterDeadline public {

        if ( (!fundingGoalReached || unlockFundersBalance == true) && msg.sender != owner) {
            uint amount = balanceOf[msg.sender];
            balanceOf[msg.sender] = 0;
            if (amount > 0) {
                require(this.balance >= amount );
                if (msg.sender.send(amount)) {
                    FundTransfer(msg.sender, amount, false);
                    amountWithdrawn = safeAdd( amountWithdrawn, amount);
                } else {
                    balanceOf[msg.sender] = amount;
                  }
            }
        }
    }
    function() payable public {

      if(msg.sender != owner){

        require(crowdsaleClosed == false && crowdsaleStart == true);

        token t = token( _getTknAddr() );

        bool sucsBuyCoinAtToken; uint retPayment;
        ( sucsBuyCoinAtToken, retPayment) = t.buyCoinsCrowdSale(msg.sender, msg.value, this);
        require(sucsBuyCoinAtToken == true);

            if( retPayment > 0 ) {

              bool sucsTrPaymnt;
              sucsTrPaymnt = _safeTransferPaymnt( msg.sender, retPayment );
              require(sucsTrPaymnt == true );
            }

        uint amount = safeSub( msg.value , retPayment);
        balanceOf[msg.sender] = safeAdd( balanceOf[msg.sender] , amount);
        amountRaised = safeAdd( amountRaised, amount);

        FundTransfer(msg.sender, amount, true);
      }
    }
    function _getTknAddr() internal returns(address tkn_ma_addr){ return tkn_addr; }
}

