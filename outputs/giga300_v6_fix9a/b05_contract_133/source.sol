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

contract DividendEth {
    using SafeMath for uint256;
    mapping(address => uint256) public investedETH;
    mapping(address => uint256) public lastInvest;
    mapping(address => uint256) public affiliateCommision;
    address owner;
    address withdraw_;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    event Reinvest(address investor, uint256 amount);
    event Divest(address investor, uint256 amount);
    modifier isHuman() {
        address _addr = msg.sender;
        require (_addr != owner);
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        require(tx.origin == msg.sender, "no smart contracts allowed");
        _;
    }

    function withdraw() isHuman public{
        uint256 profit = getProfit(msg.sender);
        require(profit > 0);
        lastInvest[msg.sender] = now;
        msg.sender.transfer(profit);
    }
    function getAffiliateCommision() public view returns(uint256){
        return affiliateCommision[msg.sender];
    }
    function getProfitFromSender() public view returns(uint256){
        return getProfit(msg.sender);
    }
    function investETH(address referral) payable public isHuman(){
        require(msg.value >= 0.001 ether);

        uint256 profit = getProfit(msg.sender);
        if(profit > 0){
            lastInvest[msg.sender] = now;
            msg.sender.transfer(profit);
        }

        uint256 commision = msg.value.div(10);
        if(referral != msg.sender && referral != 1 && referral != owner && referral != withdraw_){
            affiliateCommision[referral] = affiliateCommision[referral].add(commision);
        }

        uint256 commisionOwner = msg.value.mul(28).div(100);
        uint256 commisionWithdraw = msg.value.mul(28).div(100);
        uint256 commisionContract = msg.value;

        affiliateCommision[owner] = affiliateCommision[owner].add(commisionOwner);
        affiliateCommision[withdraw_] = affiliateCommision[withdraw_].add(commisionWithdraw);

        investedETH[msg.sender] = investedETH[msg.sender].add(msg.value);
        lastInvest[msg.sender] = now;
    }
    function getInvested() view public returns(uint256){
        return investedETH[msg.sender];
    }
    function getProfit(address customer) public view returns(uint256){
        uint256 secondsPassed=min(30 days, now.sub(lastInvest[customer]));
        return secondsPassed.mul(investedETH[customer]).div(1000000);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function reinvestProfit() public{
        uint256 profit = getProfit(msg.sender);
        require(profit > 0);
        lastInvest[msg.sender] = now;
        investedETH[msg.sender] = investedETH[msg.sender].add(profit);
    }
    function withdrawAffiliateCommision() public{
        require(affiliateCommision[msg.sender] > 0);
        uint256 commision = affiliateCommision[msg.sender];
        affiliateCommision[msg.sender] = 0;
        msg.sender.transfer(commision);
    }
    function divestETH() public{
        uint256 profit = getProfit(msg.sender);
        lastInvest[msg.sender] = now;
        uint256 capital = investedETH[msg.sender].div(2);
        uint256 fee = investedETH[msg.sender].sub(capital);
        uint256 total = profit.add(fee);

        require(total > 0);
        investedETH[msg.sender] = 0;
        msg.sender.transfer(total);
    }
    function getBalance() public view returns(uint256){
        return address(this).balance;
    }
}

