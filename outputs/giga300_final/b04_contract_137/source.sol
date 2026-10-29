pragma solidity ^0.4.24;

contract Bank {
    address owner;
    uint256 public balance;
    event LogDeposit(address indexed _sender, uint256 _value);

    function getBalance()
    public view returns(uint256){
        return this.balance;
    }
    function send(address _to, uint256 _value) public {
        require(msg.sender == owner);
        _to.transfer(_value);

        emit Transfer(_to, _value);
    }
    function deposit() payable public {
        emit LogDeposit(msg.sender, msg.value);
    }
}

