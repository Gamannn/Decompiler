pragma solidity ^0.4.24;

contract Wallet {
    address private owner;
    event Destroyed(address indexed _owner);

    function () external payable {

    	emit Destroyed(owner);
    }
    function destroy()
    	external
    {
    	require(msg.sender == owner);

    	selfdestruct(owner);
    }
}

