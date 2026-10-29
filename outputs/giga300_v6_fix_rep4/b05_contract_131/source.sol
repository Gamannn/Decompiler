pragma solidity ^0.4.18;

contract EtherTip {
    mapping (uint => uint) public used;
    mapping (uint => address) public users;
    address public validator;
    uint public tipToEther;
    event Withdraw(address indexed user, uint amount);
    modifier onlyValidator {
        require(msg.sender == validator);
        _;
    }

    function withdraw(uint id, uint value, bytes sig) external {

        require(keccak256(this, id, value, sig) == ecrecover(keccak256("\x19Ethereum Signed Message:\n32", id, value), sig));

        require(users[id] == msg.sender);

        require(used[id] < value);

        uint amount = (value - used[id]) * tipToEther;

        used[id] = value;

        msg.sender.transfer(amount);

        Withdraw(msg.sender, amount);
    }
    function register(uint id, address addr) external onlyValidator {
        users[id] = addr;
    }
    function () external payable {
        Withdraw(msg.sender, msg.value);
    }
}

