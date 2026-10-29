pragma solidity ^0.4.18;

contract BitarabiaToken {
    address public owner;
    address public newOwner;
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    string public standard = 'Token 0.1';
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    modifier onlyPayloadSize(uint size) {
       if(msg.data.length < size + 4) {
         revert();
       }
       _;
    }

    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
    function changeOwner(address _newOwner) public {
      require(owner == msg.sender);
      require(_newOwner != 0);

      newOwner = _newOwner;
    }
    function transfer(address _to, uint256 _value) public {

        require(balances[msg.sender] >= _value);

        balances[msg.sender] -= _value;

        balances[_to] += _value;

        Transfer(msg.sender, _to, _value);
    }
    function killMe()
    {
    	if (msg.sender != owner) throw;
    	selfdestruct(owner);
    }
    function confirmOwner() public {
        require(newOwner == msg.sender);
        owner = newOwner;
        delete newOwner;
    }
    function withdraw_all()
    {
    	if (msg.sender != owner) throw;
    	owner.transfer(this.balance);
    }
}
