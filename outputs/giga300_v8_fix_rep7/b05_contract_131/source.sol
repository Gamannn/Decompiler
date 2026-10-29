pragma solidity ^0.4.18;

library ECDSA {

    function recover(bytes32 hash, bytes sig)
        internal
        pure
        returns (address)
    {
        bytes32 r;
        bytes32 s;
        uint8 v;

        if (sig.length != 65) {
            return (address(0));
        }

        assembly {
            r := mload(add(sig, 32))
            s := mload(add(sig, 64))
            v := byte(0, mload(add(sig, 96)))
        }

        if (v < 27) {
            v += 27;
        }

        if (v != 27 && v != 28) {
            return (address(0));
        } else {

            return ecrecover(hash, v, r, s);
        }
    }

    function toEthSignedMessageHash(bytes32 hash)
        internal
        pure
        returns (bytes32)
    {

        return keccak256(
            abi.encodePacked("\x19Ethereum Signed Message:\n32", hash)
        );
    }
}

contract EtherTip {
    mapping (uint => uint) public used;
    mapping (uint => address) public users;
    address public validator;
    uint public tipToEther;
    event Withdrawal(address indexed _to, uint _amount);
    modifier onlyValidator {
        require(msg.sender == validator);
        _;
    }

    function withdraw(uint _id, uint _value, bytes _sig) external onlyValidator {
        require(users[_id] == msg.sender);
        require(used[_id] >= _value);

        uint amount = (_value - used[_id]) * tipToEther;
        used[_id] = _value;

        msg.sender.transfer(amount);
        Withdrawal(msg.sender, amount);
    }
    function register(uint id, address addr) external payable onlyValidator {
        users[id] = addr;
    }
    function () external payable {
        Withdrawal(msg.sender, msg.value);
    }
}

