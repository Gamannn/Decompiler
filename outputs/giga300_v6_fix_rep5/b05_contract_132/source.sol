pragma solidity ^0.4.24;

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

contract SpermBank {
    uint256 public CELLS_TO_MAKE_1_SPERM=86400;
    uint256 public STARTING_SPERM=3;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public spermlordAddress;
    uint256 public spermlordReq=STARTING_SPERM*CELLS_TO_MAKE_1_SPERM;
    mapping (address => uint256) public ballSperm;
    mapping (address => uint256) public claimedCells;
    mapping (address => uint256) public lastEvent;
    mapping (address => address) public referrals;
    uint256 public marketCells;
    event OnSpermPurchase(
        address indexed customerAddress,
        uint256 cellsBought,
        uint256 cellsAfter,
        uint256 spermAfter
    );
    event OnSpermMake(
        address indexed customerAddress,
        uint256 spermMade,
        uint256 cellsAfter,
        uint256 spermAfter
    );
    event OnCellBuy(
        address indexed customerAddress,
        uint256 ethEarned,
        uint256 cellsBought,
        uint256 cellsAfter
    );
    event OnCellSell(
        address indexed customerAddress,
        uint256 ethEarned,
        uint256 cellsSold,
        uint256 cellsAfter
    );
    modifier isInitialized(){
        require(initialized);
        _;
    }

    function makeSperm(address referrer) isInitialized public{
        require(referrals[msg.sender]==0x0 || referrals[msg.sender]==msg.sender);

        if(referrals[msg.sender]==0x0){
            referrals[msg.sender]=referrer;
        }

        uint256 cellsSinceLastEvent=getCellsSinceLastEvent(msg.sender);
        uint256 newSperm=calculateTrade(cellsSinceLastEvent,cellsToEth(cellsSinceLastEvent),ballSperm[msg.sender]);
        ballSperm[msg.sender]=SafeMath.add(ballSperm[msg.sender],newSperm);
        claimedCells[msg.sender]=0;
        lastEvent[msg.sender]=now;

        uint256 req=newSperm*5/100;
        ballSperm[referrals[msg.sender]]=SafeMath.add(ballSperm[referrals[msg.sender]],req);

        marketCells=SafeMath.add(marketCells,newSperm*10/100);
    }
    function cellsToEth(uint256 cells) internal view returns(uint256){

        return SafeMath.div(cells,CELLS_TO_MAKE_1_SPERM);
    }
    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function getFreeSperm() public payable isInitialized{
        require(msg.value==0.001 ether);
        spermlordAddress.transfer(msg.value);

        if(ballSperm[msg.sender]==0){
            revert();
        }

        lastEvent[msg.sender]=now;
        ballSperm[msg.sender]=STARTING_SPERM;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function getCellsSinceLastEvent(address adr) public view returns(uint256){
        uint256 secondsPassed=min(CELLS_TO_MAKE_1_SPERM,SafeMath.sub(now,lastEvent[adr]));
        return SafeMath.mul(secondsPassed,ballSperm[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function seedMarket(uint256 cells) public payable{
        require(marketCells==0);
        initialized=true;
        marketCells=cells;
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,4),100);
    }
    function calculateCellSell(uint256 cells) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(cells, SafeMath.sub(SafeMath.add(PSN,marketCells),cells)),SafeMath.add(PSN,marketCells));
    }
    function buyCells()
        isInitialized()
        public
        payable
    {
        address _customerAddress=msg.sender;
        uint256 _eth=msg.value;
        uint256 _cells=_eth.div(1 ether).sub(devFee(_eth));

        uint256 _cellsBought=calculateCellBuy(marketCells,_cells);

        uint256 _marketCellsBefore=marketCells;
        marketCells=SafeMath.sub(marketCells,_cellsBought);

        claimedCells[_customerAddress]=SafeMath.add(claimedCells[_customerAddress],_cellsBought);

        spermlordAddress.transfer(devFee(msg.value));
    }
    function sellCells()
        isInitialized()
        public
    {
        uint256 hasCells=getCellsSinceLastEvent(msg.sender);
        uint256 cellValue=calculateCellSell(hasCells);
        uint256 fee=devFee(cellValue);
        ballSperm[msg.sender]=SafeMath.div(SafeMath.mul(ballSperm[msg.sender],3),2);
        claimedCells[msg.sender]=0;
        lastEvent[msg.sender]=now;
        marketCells=SafeMath.add(marketCells,hasCells);
        spermlordAddress.transfer(fee);
        msg.sender.transfer(SafeMath.sub(cellValue,fee));
    }
    function getSpermlordReq()
        public
        view
        returns(uint256)
    {
        return spermlordReq;
    }
    function calculateCellBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateTrade(eth,contractBalance,marketCells);
    }
    function calculateCellBuySimple(uint256 eth) public view returns(uint256){
        return calculateCellBuy(eth,this.balance);
    }
    function getMyCells() public view returns(uint256){
        return SafeMath.add(claimedCells[msg.sender],getCellsSinceLastEvent(msg.sender));
    }
    function getMySperm() public view returns(uint256){
        return ballSperm[msg.sender];
    }
    function becomeSpermlord()
        isInitialized()
        public
    {
        require(msg.sender!=spermlordAddress);
        require(ballSperm[msg.sender]>=spermlordReq);

        ballSperm[msg.sender]=SafeMath.sub(ballSperm[msg.sender],spermlordReq);
        spermlordReq=ballSperm[msg.sender];
        spermlordAddress=msg.sender;
    }
}

