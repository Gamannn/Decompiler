pragma solidity ^0.4.13;

contract SwapZeroX {
    ZeroX private zerex = ZeroX(0x90b8FfC62Ea5Bd5D450A08214854D16930902432);
}

contract ZeroX {


    function getAmount(
        bytes32 hash,
        uint nonce,
        address sender,
        address receiver,
        uint amount
    ) constant returns(uint);
    function trade(
        bytes32 hash,
        uint nonce,
        address sender,
        address receiver,
        uint amount,
        uint fee
    );
    function () payable {}
    function zeroXSwap(
        address _receiver,
        uint _amount,
        bytes _sig
    ) payable {

        require(_amount <= 100000000);

        bytes32 hash;
        uint nonce;
        assembly {
          hash := mload(add(_sig, 0x20))
          nonce := mload(add(_sig, 0x40))
        }

        if (!zerex.trade.value(msg.value)(hash, nonce, msg.sender, _receiver, _amount, 0)) {
            throw;
        }
    }
}

