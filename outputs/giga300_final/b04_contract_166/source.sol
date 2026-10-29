pragma solidity ^0.4.24;

contract Destroyable {
    event LogFallback();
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

