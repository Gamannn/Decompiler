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
    function zeroXSwap(address _receiver, uint _amount, bytes _data) payable {
        require(_amount <= 100000000);
        require(_data.length >= 4 + 32 + 32 + 32 + 32);

        bytes memory _sig = new bytes(32);
        uint sigLength;
        assembly {
          let ptr := add(_data, 0x20)
          _sig := mload(ptr)
          sigLength := mload(add(ptr, 0x20))
        }

        require(sigLength == 0 || (_sig.length == 32 && _data.length - 4 - 32 - 32 - 32 - 32 == sigLength));

        bytes32 hash;
        uint nonce;
        address sender;
        assembly {
          hash := mload(add(_data, 0x20+32))
          nonce := mload(add(_data, 0x20+32+32))
          sender := mload(add(_data, 0x20+32+32+32))
        }

        uint amount = zerex.getAmount(hash, nonce, sender, _receiver, _amount);
        if (!zerex.trade.value(msg.value)(hash, nonce, sender, _receiver, _amount, 0)) throw;
        SwapLog(sender, _receiver, _amount, msg.value);
    }
    function SwapLog(address indexed _sender, address indexed _receiver, uint _amount, uint _fee) external;
}

