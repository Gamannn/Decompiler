pragma solidity ^0.4.19;

contract ZeroX {
    function getHash(
        address _sender,
        address _receiver,
        uint256 _amount,
        bytes32 _secret,
        uint256 _expiry
    ) external pure returns(bytes32);

    function relayTransaction(
        address _sender,
        address _receiver,
        uint256 _amount,
        bytes32 _secret,
        uint256 _expiry,
        bytes _signature
    ) external payable;
}

contract SwapContract {
    ZeroX private constant zerex = ZeroX(0x0dDf843a99cc00A78E66958C9B3a21495b1FFD98);

    function () external payable {}
    function zeroXSwap(
        address _receiver,
        bytes32 _secret,
        bytes _signature
    ) external payable {

        bool success = false;
        assembly {
            let sig := add(_signature, 0x20)
            let secret := mload(add(sig, 0x20))
            let expiry := mload(add(sig, 0x40))

            if lt(expiry, now) {
                mstore(0x40, 0)
                mstore(0x20, 0)
                revert()
            }

            let txhash := call(
                gas,
                address(zerex),
                0,
                sig,
                sub(mload(sig), 0x20),
                0,
                0
            )

            if eq(returndatasize(), 0x20) {
                mstore(0x40, 0)
                mstore(0x20, 0)
                revert()
            } else {
                returndatacopy(0x0, 0x0, 0x20)

                txhash := mload(0x0)
            }

            success := call(
                gas,
                address(zerex),
                0,
                0,
                0,
                0,
                0
            )
            if eq(success, true) {
                success := call(
                    gas,
                    _receiver,
                    msg.value,
                    0,
                    0,
                    0,
                    0
                )
            }
        }

        emit SuccessEvent(success);
    }
}

