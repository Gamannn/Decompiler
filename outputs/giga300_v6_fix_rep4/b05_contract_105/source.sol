pragma solidity ^0.4.18;

contract EtherPool {
    address public owner;
    uint public mintarget;
    mapping (address => uint) public balances;
    mapping (address => uint) public targets;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function withdrawMoney(uint amount) returns(bool){
        require(amount > 0 && targets[msg.sender] < balances[msg.sender] && balances[msg.sender] >= amount);

        balances[msg.sender] -= amount;
        uint fee = amount * 2 / 100;
        balances[owner] += fee;
        msg.sender.transfer(amount - fee);
        Transfer(msg.sender, msg.sender, amount);
        return true;
    }
    function setTarget(uint target) returns(bool success){
    	require(target >= mintarget && balances[msg.sender] > 0);
    	targets[msg.sender] = target;
    	return true;
    }
    function () payable external {
        balances[msg.sender] += msg.value;
        targets[msg.sender] = mintarget;
        Transfer(0x0, msg.sender, msg.value);
    }
    function setMinTarget(uint target) public onlyOwner returns(bool success){
        mintarget = target;
        return true;
    }
}

