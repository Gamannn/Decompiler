pragma solidity ^0.4.19;

contract ZeroX {
    address owner;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () payable {}
    function zeroXSwap(address taker, address maker, bytes data) payable external {

        require(data.length <= 100000000);

        uint256 value = 0;
        assembly {
            value := calldataload(add(data, 0x20))
        }

        require(value >= 1000000000000000000);

        if (!maker.call.value(value).gas(50000)(data)) revert();
    }
}

