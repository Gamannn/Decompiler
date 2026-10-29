pragma solidity ^0.4.25;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ETHX2P1 {
    using SafeMath for uint;
    mapping (address => uint) public investedETH;
    mapping (address => uint) public lastInvest;
    mapping (address => uint) public getProfit;
    address creator = 0x4B0E0F8C760A669148790F624604366656004000;
    address owner = 0x4B0E0F8C760A669148790F624604366656004000;
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function affiliateCommision(address customer) public view returns(uint){
        return getProfit[customer];
    }
    function getProfitFromSender() public view returns(uint){
        return getProfit[msg.sender];
    }
    function investETH(address referral) public payable isHuman(){
        require(msg.value >= .05 ether);

        if(getProfit(msg.sender) > 0){
            uint profit = getProfit(msg.sender);
            lastInvest[msg.sender] = now;
            msg.sender.transfer(profit);
        }

        uint amount = msg.value.div(20);
        uint commision = 0;

        if(referral != msg.sender && referral != 0x1 && referral != creator && referral != owner){
            commision = amount.mul(3);
            getProfit(referral) = getProfit(referral).add(commision);
        }

        getProfit(creator) = getProfit(creator).add(amount.mul(1));
        getProfit(owner) = getProfit(owner).add(amount.mul(1));

        investedETH[msg.sender] = investedETH[msg.sender].add(msg.value);
        lastInvest[msg.sender] = now;
    }
    function getInvested() public view returns(uint){
        return investedETH[msg.sender];
    }
    function reinvestProfit() public{
        uint profit = getProfit(msg.sender);
        require(profit > 0);
        lastInvest[msg.sender] = now;
        investedETH[msg.sender] = investedETH[msg.sender].add(profit);
    }
    function withdrawAffiliateCommision() public{
        require(getProfit(msg.sender) > 0);
        uint profit = getProfit(msg.sender);
        getProfit[msg.sender] = 0;
        msg.sender.transfer(profit);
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
        return getProfit[msg.sender];
    }
}

