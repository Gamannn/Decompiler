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
    address owner = msg.sender;
    mapping(address => uint256) public getInvested;
    mapping(address => uint256) public lastInvest;
    uint256 public getBalance;
    uint256 public getProfitFromSender;
    mapping(address => uint256) public affiliateCommision;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function withdraw() public {
        uint256 profit = getProfit(msg.sender);
        require(profit > 0);
        lastInvest[msg.sender] = now;
        msg.sender.transfer(profit);
    }
    function getAffiliateCommision() view public returns (uint256){
        return affiliateCommision[msg.sender];
    }
    function investETH(address referral) payable public {
        require(msg.value >= 0.001 ether);

        if(getProfit(msg.sender) > 0){
            uint256 profit = getProfit(msg.sender);
            lastInvest[msg.sender] = now;
            msg.sender.transfer(profit);
        }

        uint256 commision = msg.value.div(20);
        if(referral != msg.sender && referral != 1 && referral != owner && referral != address(this)){
            affiliateCommision[referral] = affiliateCommision[referral].add(commision);
        }
        affiliateCommision[owner] = affiliateCommision[owner].add(commision);
        affiliateCommision[1] = affiliateCommision[1].add(commision);

        getInvested[msg.sender] = getInvested[msg.sender].add(msg.value);
        lastInvest[msg.sender] = now;
    }
    function getProfit(address _investor) view public returns (uint256){
        uint256 secondsPassed = SafeMath.sub(now, lastInvest[_investor]);
        return SafeMath.div(SafeMath.mul(secondsPassed, getInvested[_investor]), 1 days);
    }
    function investedETH(address _investor) public view returns (uint256){
        return getInvested[_investor];
    }
    function reinvestProfit() public {
        uint256 profit = getProfit(msg.sender);
        require(profit > 0);
        lastInvest[msg.sender] = now;
        getInvested[msg.sender] = getInvested[msg.sender].add(profit);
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
        uint256 capital = getInvested[msg.sender].div(5);
        uint256 dividends = getInvested[msg.sender].sub(capital);
        uint256 total = dividends.add(profit);
        require(total > 0);
        getInvested[msg.sender] = 0;
        msg.sender.transfer(total);
    }
}

