pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function ceoAddress() public view returns(address){
        return ceoAddress;
    }
    function getBalance() public view returns(uint256){
        return tokenContract.balanceOf(this);
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(PSN,rs),rt)));
    }
    function calculateEggBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateTrade(eth,contractBalance,marketEggs);
    }
    function seedMarket(uint256 eggs) public payable{
    require(marketEggs==0);
    require(msg.sender == ceoAddress());
    initialized = true;
    marketEggs=eggs;
    }
    function getMyEggs() public view returns(uint256){
        return claimedEggs[msg.sender].add(getEggsSinceLastHatch(msg.sender));
    }
    function calculateEggBuySimple(uint256 eth) public view returns(uint256){
        return calculateEggBuy(eth,tokenPriceInitial);
    }
    function calculateEggSell(uint256 eggs) public view returns(uint256){
        return calculateTrade(eggs,marketEggs,totalSupply);
    }
    function getContractDividends() public view returns(uint256){
        return tokenContract.balanceOf(this);
    }
    function getMyShrimp() public view returns(uint256){
        return(hatcheryShrimp[msg.sender]);
    }
    function getEggsSinceLastHatch(address adr) public view returns(uint256){
        uint256 secondsPassed=min(EGGS_TO_HATCH_1SHRIMP,SafeMath.sub(now,lastHatch[adr]));
        return secondsPassed.mul(hatcheryShrimp[adr]);
    }
    function reinvest() payable{
        if(tokenContract.balance > 1){
            tokenContract.reinvest();
        }
    }
    function () payable public {}
}

// dropped 4 malformed fragment(s) from the model output
