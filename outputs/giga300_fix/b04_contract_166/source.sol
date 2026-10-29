pragma solidity ^0.4.24;

contract Destroyable {
    address owner;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable external {
        emit LogFallback();
    }
    function destroy()
    public
    onlyOwner
    {
        selfdestruct(owner);
    }
}

