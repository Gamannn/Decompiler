pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ETHMiner {
    using SafeMath for uint256;
    mapping (address => uint256) public investedETH;
    mapping (address => uint256) public lastInvest;
    mapping (address => uint256) public affiliateCommision;
    address owner;
    address miner;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isOwner(){
        require(msg.sender==owner);
        _;
    }

    function withdraw() public{
        uint256 profit=getProfit(msg.sender);
        require(profit>0);
        lastInvest[msg.sender]=now;
        msg.sender.transfer(profit);
    }
    function getAffiliateCommision() public view returns(uint256){
        return affiliateCommision[msg.sender];
    }
    function getProfitFromSender() public view returns(uint256){
        return getProfit(msg.sender);
    }
    function investETH(address referrer) public payable{
        require(msg.value>=0.1 ether);
        uint256 commision= msg.value/100*15;
        if(investedETH[msg.sender]>0){
            uint256 profit=getProfit(msg.sender);
            if(profit>0){
                msg.sender.transfer(profit);
            }
        }else{

            if(referrer!=msg.sender && referrer!=miner && referrer!=owner){

                affiliateCommision[referrer]=affiliateCommision[referrer].add(commision);

            }
        }
        uint256 capital=msg.value-commision;
        investedETH[msg.sender]=investedETH[msg.sender].add(capital);
        lastInvest[msg.sender]=now;
    }
    function getInvested() public view returns(uint256){
        return investedETH[msg.sender];
    }
    function getProfit(address adr) public view returns(uint256){
        uint256 secondsPassed=min(now-lastInvest[adr], 30 days);
        return secondsPassed.mul(investedETH[adr]).div(3 days);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function reinvestProfit() public{
        uint256 profit = getProfit(msg.sender);
        require(profit>0);
        lastInvest[msg.sender] = now;
        investedETH[msg.sender] = investedETH[msg.sender].add(profit);
    }
    function withdrawAffiliateCommision() public{
        require(affiliateCommision[msg.sender]>0);
        uint256 commision=affiliateCommision[msg.sender];
        affiliateCommision[msg.sender]=0;
        msg.sender.transfer(commision);
    }
    function divestETH() public{
        uint256 profit=getProfit(msg.sender);
        lastInvest[msg.sender]=now;
        uint256 commision=profit.mul(5).div(100);
        uint256 taxedProfit=profit.sub(commision);
        uint256 total=taxedProfit.add(investedETH[msg.sender]);
        require(total>0);
        investedETH[msg.sender]=0;
        msg.sender.transfer(total);
    }
    function getBalance() public view returns(uint256){
        return address(this).balance;
    }
}

