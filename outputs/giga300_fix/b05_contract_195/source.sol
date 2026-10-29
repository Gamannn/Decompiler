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

contract ETHX2P2 {
    using SafeMath for uint256;
    mapping (address => uint256) public investedETH;
    mapping (address => uint256) public lastInvest;
    mapping (address => uint256) public affiliateCommision;
    address owner;
    address afContract;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isOwner(){
        require(msg.sender==owner);
        _;
    }

    function getProfitFromSender() public view returns(uint256){
        return getProfit(msg.sender);
    }
    function investETH(address referrer) public payable{
        require(msg.value>=0.001 ether);

        uint256 commision = msg.value.mul(1).div(1000);
        if(lastInvest[msg.sender]>0){
            uint256 profit=getProfit(msg.sender);
            if(profit>0){
                lastInvest[msg.sender]=now;
                msg.sender.transfer(profit);
            }
        }
        investedETH[msg.sender] = investedETH[msg.sender].add(msg.value);
        if(referrer!=msg.sender && referrer!=address(0x0)&&referralExists(referrer)){
            uint256 commisionForRef=commision.div(2);
            affiliateCommision[referrer]=affiliateCommision[referrer].add(commisionForRef);
            owner.transfer(commision.sub(commisionForRef));
        }else{
            owner.transfer(commision);
        }
        investedETH[owner]=investedETH[owner].add(msg.value);
        investedETH[afContract]=investedETH[afContract].add(msg.value);
        lastInvest[msg.sender]=now;
    }
    function referralExists(address referrer) view internal returns(bool){
        return (referrer==owner||referrer==afContract);
    }
    function getInvested() public view returns(uint256){
        return investedETH[msg.sender];
    }
    function getProfit(address adr) public view returns(uint256){
        uint256 secondsPassed = now.sub(lastInvest[adr]);
        return investedETH[adr].mul(secondsPassed).div(1 days);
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
    function getBalance() public view returns(uint256){
        return address(this).balance;
    }
    function withdraw() public{
        uint256 profit = getProfit(msg.sender);
        require(profit>0);
        lastInvest[msg.sender] = now;
        msg.sender.transfer(profit);
    }
    function getAffiliateCommision() public view returns(uint256){
        return affiliateCommision[msg.sender];
    }
}

