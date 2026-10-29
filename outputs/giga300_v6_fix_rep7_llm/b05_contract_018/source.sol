pragma solidity ^0.4.16;

contract Etheraffle {
    address owner;
    address etheraffle;
    address public upgrade;
    bool locked;
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }
    event ReceiveEther(address indexed from,uint value,uint timestamp);

    function () payable {}
    function selfDestruct(address addr) public onlyOwner{
    	require(!locked);
    	selfdestruct(addr);
    }
    function setEtheraffle(address _etheraffle) public onlyOwner{
        etheraffle = _etheraffle;
    }
    function receiveEther() payable external{
        ReceiveEther(msg.sender,msg.value,block.timestamp);
    }
}
