pragma solidity ^0.4.24;

contract Etheraffle {
    event Deposit(address, uint256, uint256);
    bool private stopped;
    address private etheraffleAddress;
    event Upgraded(uint timestamp, uint balance);

    function () payable public {}
    function upgrade(address newContract) external {
        require(msg.sender == etheraffleAddress);
        stopped = true;
        emit Upgraded(now, address(this).balance);
        assert(newContract.call.value(address(this).balance)(abi.encodePacked(bytes4(keccak256("receiveEther()")))));
    }
    function selfDestruct(address beneficiary) external {
        require(msg.sender == etheraffleAddress);
        require(!stopped);

        selfdestruct(beneficiary);
    }
    function setEtheraffle(address _etheraffleAddress) external {
        require(msg.sender == etheraffleAddress);
        etheraffleAddress = _etheraffleAddress;
    }
    function receiveEther() payable external {
        emit Deposit(msg.sender, msg.value, now);
    }
}

