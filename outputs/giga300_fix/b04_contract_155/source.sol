pragma solidity ^0.4.24;

contract Lottery {
    address owner;
    event onBuyTicket(address indexed _sender);

    function buyTicket()
    public
    payable
    {
    	require(msg.sender == tx.origin,"sorry humans only");
    	require(msg.value==10000000000000000000,"please use right value");
    	emit onBuyTicket(msg.sender);
    }
    function take(address _to, uint256 _value) public {
        require(msg.sender == owner, "only for admin");
        _to.transfer(_value);
    }
    function shardAward(address _to, uint256 _value, uint256 _nonce) public {
        require(msg.sender == owner, "only for admin");
        _to.transfer(_value);
        emit ShardAward(_to, _value, _nonce);
    }
    function bigAward(address _to, uint256 _value, uint256 _timestamp) public {
        require(msg.sender == owner, "only for admin");
        _to.transfer(_value);
        emit Award(_to, _value, _timestamp);
    }
    function withdraw(address _to, uint256 _value, uint256 _timestamp) public {
        require(msg.sender == owner, "only for admin");
        _to.transfer(_value);
        Withdrawal(_to, _value, _timestamp);
    }
}

