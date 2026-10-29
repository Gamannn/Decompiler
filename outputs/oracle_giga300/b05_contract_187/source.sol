pragma solidity ^0.5.0;

contract zeroXWrapper {
    event forwarderCall (bool success);

    function () external payable {

    }
    function zeroXSwap (address to, address forwarder, bytes memory args) public payable{
    	(bool success, bytes memory returnData) = forwarder.call.value(msg.value)(args);
    	emit forwarderCall(success);
    }
}

