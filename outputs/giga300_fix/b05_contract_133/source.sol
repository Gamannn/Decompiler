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
    mapping (address => uint256) public getProfit;
    address owner;
    address miner;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isOwner(){
        require(msg.sender==owner);
        _;
    }

    function withdraw() public{
        uint256 profit = getProfit(msg.sender);
        require(profit>0);
        lastInvest[msg.sender] = now;
        msg.sender.transfer(profit);
    }
    function getAffiliateCommision() public view returns(uint256){
        return investedETH[msg.sender];
    }
    function getProfitFromSender() public view returns(uint256){
        return getProfit[msg.sender];
    }
    function getInvested() public view returns(uint256){
        return investedETH[msg.sender];
    }
    function reinvestProfit() public{
        uint256 profit = getProfit(msg.sender);
        require(profit>0);
        lastInvest[msg.sender] = now;
        investedETH[msg.sender] = investedETH[msg.sender].add(profit);
    }
    function withdrawAffiliateCommision() public{
        require(getAffiliateCommision()>0);
        uint256 commision=getAffiliateCommision();
        getProfit[msg.sender]=0;
        msg.sender.transfer(commision);
    }
    function divestETH() public{
        uint256 profit=getProfit(msg.sender);
        lastInvest[msg.sender]=now;
        uint256 fee=profit.div(2);
        uint256 taxedProfit=fee.sub(profit.mul(1).div(100));
        require(taxedProfit>0);
        investedETH[msg.sender]=0;
        msg.sender.transfer(taxedProfit);
    }
    function getBalance() public view returns(uint256){
        return address(this).balance;
    }
}


// dropped 1 malformed fragment(s) from the model output
