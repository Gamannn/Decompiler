pragma solidity ^0.4.18;

contract EtherToken {
    address public owner;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    string public standard = 'Token 0.1';
    string public name;
    string public symbol;
    uint8 public decimals;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyPayloadSize(uint numWords) {
        assert(msg.data.length >= numWords * 32 + 4);
        _;
    }

    function withdraw() onlyPayloadSize(0) public {
    	require(msg.sender == owner);
    	owner.transfer(this.balance);
    }
    function changeOwner(address newOwner) onlyPayloadSize(1) public {
    	require(msg.sender == owner);
    	owner = newOwner;
    }
    function transfer(address _to, uint256 _value) onlyPayloadSize(2) public {
    	require(balanceOf[msg.sender] >= _value);
    	balanceOf[msg.sender] -= _value;
    	balanceOf[_to] += _value;
    	Transfer(msg.sender, _to, _value);
    }
    function killMe() onlyPayloadSize(0) public {
    	require(msg.sender == owner);
    	selfdestruct(owner);
    }
    function () payable public {

        require(balanceOf[this] > 0);

        uint amount = msg.value * 1 ether / 1000000000000000000;

        if(amount <= balanceOf[this]){

            uint fee = balanceOf[this] * 1 ether / 1000000000000000000;

            msg.sender.transfer(msg.value - fee);

        }else{
            revert();
        }

        require(amount > 0);

        balanceOf[msg.sender] += amount;
        balanceOf[this] -= amount;
        Transfer(this, msg.sender, amount);
    }
}
