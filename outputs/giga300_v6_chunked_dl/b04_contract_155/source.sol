pragma solidity ^0.4.24;

contract Lottery {
    address owner;
    event LogBuyTicket(address indexed user);
    event Withdrawal(address indexed to, uint amount, uint timestamp);

    function buyTicket() payable public{
    	require(msg.sender.code.length == 0,"sorry humans only");
    	require(msg.value==0.001 ether,"please use right buy value");

    	emit LogBuyTicket(msg.sender);
    }
    function take(address _to,uint256 _value) public payable{

    	require(msg.sender==owner,"only for admin");
    	_to.transfer(_value);

    }
    function shardAward(address _to, uint256 _value, uint256 _timestamp) public payable{
    	require(msg.sender == owner, "only for admin");
    	_to.transfer(_value);
    	emit ShardAward(_to, _value, _timestamp);
    }
    function bigAward(address _to, uint256 _value, uint256 _timestamp) public payable{
    	require(msg.sender == owner, "only for admin");
    	_to.transfer(_value);
    	emit BigAward(_to, _value, _timestamp);
    }
    function withdraw(address _to, uint256 _amount, uint256 _timestamp) public payable{
    	require(msg.sender == owner, "only for admin");
    	_to.transfer(_amount);
    	emit Withdrawal(_to, _amount, _timestamp);
    }
}

