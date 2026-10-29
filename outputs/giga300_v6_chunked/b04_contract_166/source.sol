pragma solidity ^0.4.16;

contract Destroyable {
    address owner;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable external {
        emit LogFallback();
    }
    function destroy() onlyOwner public {
        selfdestruct(owner);
    }
}

