pragma solidity ^0.5.10;

contract Delegator {
    address payable public implementation;
    bool public isPayable;
    event DelegateCalled(address indexed _delegate, uint _methodId);
    modifier onlyDelegatableFunctions() {
        assembly {

            let ptr := mload(0x40)

            calldatacopy(ptr, 0, calldatasize())

            let result := delegatecall(gas, sload(implementation_slot), ptr, calldatasize(), 0, 32)

            returndatacopy(ptr, 0, returndatasize())

            switch result

            case 0 { revert(ptr, returndatasize()) }
            default { return(ptr, returndatasize()) }
        }
    }

    function () external payable {
    }
    function drain() external payable {
        require(msg.sender == implementation, "only implementation can call this");
        if (!msg.sender.call.value(address(this).balance)()) {}
    }
}

