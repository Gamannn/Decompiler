pragma solidity ^0.4.16;

contract Destroyable {
    address owner;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    event Fallback();

    function () payable external {
        emit Fallback();
    }
    function destroy()
    public
    onlyOwner
    {
        selfdestruct(owner);
    }
}

