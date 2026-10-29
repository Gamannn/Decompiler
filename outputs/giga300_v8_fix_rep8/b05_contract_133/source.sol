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
    mapping (address => uint256) public getInvested;
    mapping (address => uint256) public lastInvest;
    mapping (address => uint256) public getProfit;
    address owner;
    address private wallet = 0x0000000000000000000000000000000000000001;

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
    function investETH(address _affiliate) public payable {
        require(msg.value >= .01 ether);

        if(getProfit[msg.sender] > 0){
            uint256 profit = getProfit(msg.sender);
            lastInvest[msg.sender] = now;
            msg.sender.transfer(profit);
        }

        uint256 amount = msg.value.div(10);
        uint256 commision = 0;

        if(_affiliate != msg.sender && _affiliate != 1 && _affiliate != owner){

            getProfit[_affiliate] = getProfit[_affiliate].add(amount.mul(10).div(40));
        }

        getProfit[owner] = getProfit[owner].add(amount.mul(4).div(40));

        getProfit[wallet] = getProfit[wallet].add(amount.mul(4).div(40));

        getInvested[msg.sender] = getInvested[msg.sender].add(msg.value);
        lastInvest[msg.sender] = now;
    }
    function investedETH(address _investor) public view returns (uint256) {
        return getInvested[_investor];
    }
    function reinvestProfit() public {
        uint256 profit = getProfit(msg.sender);
        require(profit > 0);

        lastInvest[msg.sender] = now;
        getInvested[msg.sender] = getInvested[msg.sender].add(profit);
    }
    function withdrawAffiliateCommision() public {
        require(getProfit(msg.sender) > 0);
        uint256 commision = getProfit(msg.sender);
        getProfit[msg.sender] = 0;
        msg.sender.transfer(commision);
    }
    function divestETH() public {
        uint256 profit = getProfit(msg.sender);
        lastInvest[msg.sender] = now;
        uint256 capital = getInvested[msg.sender];
        uint256 fee = capital.mul(2).div(100);
        uint256 amount = capital.sub(fee).sub(profit);
        require(amount > 0);
        getInvested[msg.sender] = 0;
        msg.sender.transfer(amount);
    }
    function getBalance() public view returns(uint256){
        return address(this).balance;
    }
}

