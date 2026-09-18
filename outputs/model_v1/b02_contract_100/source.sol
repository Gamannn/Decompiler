pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function getMyIdeas() public view returns(uint256){
        return getIdeasSinceLastDeploy(msg.sender).add(claimedIdeas[msg.sender]);
    }
    function calculateIdeaBuy(uint256 eth,uint256 contract_balance) public view returns(uint256){
        return calculateTrade(eth,contract_balance,marketIdeas);
    }
    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function initialized() public view returns(bool){
        return initialized_;
    }
    function arrayOfClones(address _owner) view returns(uint256){
        return balances[_owner];
    }
    function calculateTrade(uint256 rt,uint256 rs,uint256 bs) public view returns(uint256){
        return calculateTrade(rt,rs,bs,marketIdeas);
    }
    function devFee(uint256 amount) public pure returns(uint256){
        return amount.mul(1).div(100);
    }
    function claimedIdeas(address _customerAddress) public view returns(uint256){
        return referrals[_customerAddress];
    }
    function calculateIdeaSell(uint256 _amountOfIdeas) public view returns(uint256){
        return calculateTrade(_amountOfIdeas,marketIdeas,this.balance);
    }
    function lastDeploy(address _customerAddress) public view returns(uint256){
        return last_deploy[_customerAddress];
    }
    function referrals(address _referral) public view returns(address){
        return referrals[_referral];
    }
    function currentNorsefire() public view returns (Norsefire) {
        return Norsefire(currentNorsefirePrice);
    }
    function getNorsefirePrice() public view returns(uint256){
        return currentNorsefirePrice;
    }
    function getIdeasSinceLastDeploy(address _customerAddress) public view returns(uint256){
        uint256 ideas_since_last_deploy = safeSub(marketIdeas, lastDeploy(_customerAddress));
        return safeDiv(ideas_since_last_deploy.mul(clones_to_create_one_idea),getMyClones());
    }
    function calculateIdeaBuySimple(uint256 eth) public view returns(uint256){
        return calculateIdeaBuy(eth, address(this).balance);
    }
    function releaseTheOriginal(uint256 _norsefirePrice) public payable{
    require(msg.sender == owner);
    require(norsefirePrice != 0);

    currentNorsefirePrice = _norsefirePrice;
    norsefirePrice = 0;
    emitNorsefirePriceChange();
    }
    function getMyClones() public view returns(uint256){
        return clones[msg.sender];
    }
}

// dropped 8 malformed fragment(s) from the model output
