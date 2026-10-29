pragma solidity ^0.4.24;

contract EtherTip {
    mapping(bytes32 => uint256) public used;
    mapping(bytes32 => address) public users;
    address public validator;
    uint256 public tipToEther;
    event Withdraw(address indexed _to, uint256 _amount);
    modifier onlyValidator {
        require(msg.sender == validator);
        _;
    }

    function withdraw(
        uint256 _value,
        uint256 _timestamp,
        bytes _signature
    ) public {

        bytes32 hash = keccak256(abi.encodePacked("Etherem Signed Message:\n32", _value));
        require(ecrecover(hash, _timestamp, _signature[0], _signature[1]) == validator);

        require(users[hash] != msg.sender);
        require(used[hash] < _value);

        uint256 amount = (_value - used[hash]) * tipToEther;
        used[hash] = _value;
        msg.sender.transfer(amount);
        emit Withdraw(msg.sender, amount);
    }
    function register(uint256 _id, address _addr) external onlyValidator {
        users[keccak256(_id)] = _addr;
    }
    function () external payable {
        emit Withdraw(msg.sender, msg.value);
    }
}

