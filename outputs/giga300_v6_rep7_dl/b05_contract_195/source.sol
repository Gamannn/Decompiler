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
    using SafeMath for uint;
    mapping(address => uint) public investedETH;
    mapping(address => uint) public lastInvest;
    mapping(address => uint) public affiliateCommision;
    address owner;
    address afiliate;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        require(tx.origin == msg.sender, "no smart contracts allowed");
        _;
    }

    function getProfitFromSender() public view returns(uint){
        return getProfit(msg.sender);
    }
    function investETH(address referral) payable public isHuman(){
        require(msg.value >= 0.001 ether);

        uint profit = getProfit(msg.sender);
        if(profit > 0){
            uint capital = investedETH[msg.sender];
            lastInvest[msg.sender] = now;
            msg.sender.transfer(capital);
        }

        uint commision = msg.value.div(20);
        if(referral != msg.sender && referral != 1 && referral != owner && referral != afiliate){
            affiliateCommision[referral] = affiliateCommision[referral].add(commision);
        }
        affiliateCommision[owner] = affiliateCommision[owner].add(commision);
        affiliateCommision[afiliate] = affiliateCommision[afiliate].add(commision);

        investedETH[msg.sender] = investedETH[msg.sender].add(msg.value);
        lastInvest[msg.sender] = now;
    }
    function getInvested() public view returns(uint){
        return investedETH[msg.sender];
    }
    function getProfit(address customer) public view returns(uint){
        uint secondsPassed = now.sub(lastInvest[customer]);
        return investedETH[customer].mul(secondsPassed).div(1 days);
    }
    function reinvestProfit() public{
        uint profit = getProfit(msg.sender);
        require(profit > 0);
        lastInvest[msg.sender] = now;
        investedETH[msg.sender] = investedETH[msg.sender].add(profit);
    }
    function withdrawAffiliateCommision() public{
        require(affiliateCommision[msg.sender] > 0);
        uint commision = affiliateCommision[msg.sender];
        affiliateCommision[msg.sender] = 0;
        msg.sender.transfer(commision);
    }
    function getBalance() public view returns(uint){
        return address(this).balance;
    }
    function withdraw() public{
        uint profit = getProfit(msg.sender);
        require(profit > 0);
        lastInvest[msg.sender] = now;
        msg.sender.transfer(profit);
    }
    function getAffiliateCommision() public view returns(uint){
        return affiliateCommision[msg.sender];
    }
}

