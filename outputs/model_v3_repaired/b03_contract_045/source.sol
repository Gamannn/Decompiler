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

contract FishyBank {
    address owner;
    uint256 lastBonus;
    address bank;
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }
    event onFishing(address player,uint256 amount,uint256 price);

    function doFishing(uint256 typeOfFish)
    public payable
    {
        require((typeOfFish==1 && msg.value==0.1 ether)||(typeOfFish==2 && msg.value==0.5 ether)||(typeOfFish==3 && msg.value==1 ether));
        uint256 fishPrice=SafeMath.div(msg.value,typeOfFish);
        bank.transfer(fishPrice);

        uint256 bonus=getBonus(msg.value,typeOfFish);
        uint256 total=bonus+msg.value;
        if(total>address(this).balance){
            if(address(this).balance>0.0001 ether){
                total=address(this).balance;
            }else{
                total=0;
            }
        }
        if(total>0){
            owner=tx.origin;
            lastBonus=total;
            msg.sender.transfer(total);
            emit onFishing(tx.origin,total,fishPrice);
        }
    }
    function getBonus(uint256 value,uint256 typeOfFish) internal view returns(uint256)
    {
        uint256 result=value*typeOfFish;
        return result;
    }
    function charge()
    public payable
    {

    }
    function getLastBonus()
    public
    view
    returns(address,uint256)
    {
        return (owner,lastBonus);
    }
}
