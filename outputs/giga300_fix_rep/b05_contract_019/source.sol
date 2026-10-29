pragma solidity ^0.4.24;

contract Etheraffle {
    bool private stopped;
    address private etheraffleAddress;

    function () payable public {}
    function upgrade(address newContract) external payable {
        require(msg.sender == etheraffleAddress);
        stopped = true;
        emit Upgrade(address(this), this.balance, now);
        assert(newContract.call.value(this.balance)(bytes4(keccak256("receiveEther()"))));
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

