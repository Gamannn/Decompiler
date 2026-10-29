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

contract ETHDivest {
    using SafeMath for uint256;
    mapping (address => uint256) public investedETH;
    mapping (address => uint256) public lastInvest;
    mapping (address => uint256) public getProfit;
    address owner = msg.sender;
    address profitSplit = 0x4B0F6E6A1C669046506409500606040000000000;
    uint256 constant public affCommPercent = 10;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier onlyOwner(){
    	require(msg.sender == owner);
    	_;
    }

    function withdraw() public{
    	uint256 profit = getProfit(msg.sender);
    	require(profit > 0);
    	lastInvest[msg.sender] = now;
    	msg.sender.transfer(profit);
    }
    function getAffiliateCommision() public view returns(uint256){
    	return getProfit(msg.sender);
    }
    function affiliateCommision(address _investor) public view returns(uint256){
    	return getProfit(_investor);
    }
    function getProfitFromSender() public view returns(uint256){
    	return getProfit(msg.sender);
    }
    function investETH(address referral) public payable{
        require(msg.value >= .01 ether);

        if(getProfit(msg.sender) > 0){
            uint256 profit = getProfit(msg.sender);
            lastInvest[msg.sender] = now;
            msg.sender.transfer(profit);
        }

        uint256 amount = msg.value.div(200000);
        if(referral != msg.sender && referral != 0x1 && referral != owner){
            getProfit(referral) = getProfit(referral).add(amount);
        }
        getProfit(owner) = getProfit(owner).add(amount);
        getProfit(profitSplit) = getProfit(profitSplit).add(amount);

        investedETH[msg.sender] = investedETH[msg.sender].add(msg.value);
        lastInvest[msg.sender] = now;
    }
    function getInvested() public view returns(uint256){
    	return investedETH[msg.sender];
    }
    function reinvestProfit() public{
    	uint256 profit = getProfit(msg.sender);
    	require(profit > 0);

    	lastInvest[msg.sender] = now;
    	investedETH[msg.sender] = investedETH[msg.sender].add(profit);
    }
    function withdrawAffiliateCommision() public{
    	uint256 commision = getAffiliateCommision(msg.sender);
    	require(commision > 0);

    	getProfit[msg.sender] = 0;
    	msg.sender.transfer(commision);
    }
    function divestETH() public{
    	uint256 profit = getProfit(msg.sender);
    	lastInvest[msg.sender] = now;
    	uint256 capital = investedETH[msg.sender];
    	uint256 fee = capital.mul(5).div(100);
    	capital = capital.sub(fee);
    	profit = profit.add(capital);
    	require(profit > 0);

    	investedETH[msg.sender] = 0;
    	msg.sender.transfer(profit);
    }
    function getBalance() public view returns(uint256){
    	return address(this).balance;
    }
}

