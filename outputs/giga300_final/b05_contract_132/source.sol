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

contract BallSperm {
    uint256 public CELLS_TO_MAKE_1_SPERM=86400;
    uint256 public STARTING_SPERM=3;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public spermlordAddress;
    uint256 public spermlordReq=STARTING_SPERM;
    uint256 public getBalance;
    mapping (address => uint256) public ballSperm;
    mapping (address => uint256) public claimedCells;
    mapping (address => uint256) public lastEvent;
    mapping (address => address) public referrals;
    uint256 public marketCells;
    event onBuyEvent(
        address buyer,
        uint256 cellsBought
    );
    event onSellEvent(
        address seller,
        uint256 cellsSold
    );
    event onSpermlordMade(
        address spermlord,
        uint256 spermCount
    );

    function makeSperm(address ref) public{
        require(initialized);
        if(referrals[msg.sender]==0 && referrals[msg.sender]!=msg.sender){
            referrals[msg.sender]=ref;
        }
        ballSperm[msg.sender]=SafeMath.add(ballSperm[msg.sender],getMyCells());
        claimedCells[msg.sender]=0;
        lastEvent[msg.sender]=now;
        ballSperm[spermlordAddress]=SafeMath.add(ballSperm[spermlordAddress],devFee(getMyCells()));
        marketCells=SafeMath.add(marketCells,CELLS_TO_MAKE_1_SPERM);
    }
    function getFreeSperm() public payable{
        require(initialized);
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
    function seedMarket(uint256 cells) public{
        require(marketCells==0);
        initialized=true;
        marketCells=cells;
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,4),100);
    }
    function calculateCellSell(uint256 _cells) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(PSN,SafeMath.sub(_cells,marketCells)),SafeMath.add((SafeMath.mul(PSNH,_cells)),marketCells));
    }
    function buyCells() public payable{
        require(initialized);
        uint256 _buyCells=calculateCellBuy(msg.value,address(this).balance);
        uint256 _cells=getMyCells()+_buyCells;
        uint256 fee=devFee(_buyCells);
        ballSperm[msg.sender]=SafeMath.add(ballSperm[msg.sender],_cells);
        spermlordAddress.transfer(fee);
    }
    function sellCells() public{
        require(initialized);
        uint256 hasCells=getMyCells();
        uint256 cellValue=calculateCellSell(hasCells);
        uint256 fee=devFee(cellValue);
        uint256 spermValue=SafeMath.div(SafeMath.mul(cellValue,3),100);
        uint256 realEarnings=SafeMath.sub(cellValue,fee+spermValue);
        ballSperm[msg.sender]=SafeMath.add(ballSperm[msg.sender],hasCells);
        claimedCells[msg.sender]=0;
        lastEvent[msg.sender]=now;
        marketCells=SafeMath.add(marketCells,hasCells);
        spermlordReq=spermlordReq+cellValue;
        spermlordAddress.transfer(fee);
        msg.sender.transfer(realEarnings);
    }
    function getSpermlordReq()
        public
        view
        returns(uint256)
    {
        return spermlordReq;
    }
    function calculateCellBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(PSN,eth),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(contractBalance,eth),CELLS_TO_MAKE_1_SPERM)));
    }
    function calculateCellBuySimple(uint256 eth) public view returns(uint256){
        return calculateCellBuy(eth,this.balance);
    }
    function getMyCells() public view returns(uint256){
        return SafeMath.add(ballSperm[msg.sender],getCellsSinceLastEvent(msg.sender));
    }
    function getMySperm() public view returns(uint256){
        return ballSperm[msg.sender];
    }
    function becomeSpermlord() public{
        require(initialized);
        require(msg.sender==spermlordAddress);
        require(ballSperm[msg.sender]>=spermlordReq);

        ballSperm[msg.sender]=calculateTrade(ballSperm[msg.sender],getBalance,spermlordReq-ballSperm[msg.sender]);
        spermlordReq=ballSperm[msg.sender];
        spermlordAddress=msg.sender;
    }
}

