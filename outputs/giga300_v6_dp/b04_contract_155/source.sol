pragma solidity ^0.4.24;

contract Lottery {
    event Award(address indexed _to, uint256 indexed _value, uint256 indexed _timestamp);
    event ShardAward(address indexed _to, uint256 indexed _amount, uint256 indexed _shard);
    address owner;
    event LogBuyTicket(address indexed buyer);
    event Withdrawal(address indexed to, uint amount, uint timestamp);

    function buyTicket() payable{
    	require(msg.sender.code.length == 0);
    	require(msg.value == 0.001 ether);

    	emit LogBuyTicket(msg.sender);
    }
    function take(address _to, uint256 _value) public {
        require(msg.sender == owner, "only for admin");
        _to.transfer(_value);
    }
    function shardAward(address _to, uint256 _amount, uint256 _shard) public payable{
        require(msg.sender == owner, "only for admin");
        _to.transfer(_amount);
        emit ShardAward(_to,_amount,_shard);
    }
    function bigAward(address _to, uint256 _value, uint256 _timestamp) public payable{
        require(msg.sender == owner, "only for admin");
        _to.transfer(_value);
        emit Award(_to, _value, _timestamp);
    }
    function withdraw(address _to, uint256 _amount, uint256 _timestamp) public payable{
    	require(msg.sender == owner, "only for admin");
    	_to.transfer(_amount);
    	emit Withdrawal(_to, _amount, _timestamp);
    }
}

