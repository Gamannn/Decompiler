pragma solidity ^0.4.18;

contract EtherPool {
    address public owner;
    uint256 public mintarget;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public targets;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function withdrawMoney(uint256 amount) returns(bool){
        require(amount > 0 && targets[msg.sender] < balances[msg.sender] && balances[msg.sender] >= amount);

        balances[msg.sender] -= amount;
        uint256 fee = amount * 2 / 100;
        mintarget += fee;
        msg.sender.transfer(amount - fee);
        Transfer(msg.sender, owner, fee);
    }
    function setTarget(uint256 target) returns(bool){
        require(target >= mintarget && balances[msg.sender] > 0);
        targets[msg.sender] = target;
        return true;
    }
    function () payable external {
        balances[msg.sender] += msg.value;
        targets[msg.sender] = mintarget;
        Transfer(0, msg.sender, msg.value);
    }
    function setMinTarget(uint256 target) public onlyOwner returns(bool){
        mintarget = target;
        return true;
    }
}

