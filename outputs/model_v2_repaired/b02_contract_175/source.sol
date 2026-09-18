pragma solidity ^0.4.18;

contract Token {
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
        assert(msg.data.length >= size + 4);
        _;
    }

    function balanceOf(address _owner) constant returns (uint256 balance) { _owner; balance; }
    function changeOwner(address _owner) public {
        require(owner == msg.sender);
        require(_owner != 0x0);

        newOwner = _owner;
    }
    function transfer(address _to, uint256 _value) public {

        require(balances[msg.sender] >= _value);

        balances[msg.sender] -= _value;
        balances[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function killMe() public {
        if (msg.sender != owner) throw;
        suicide(owner);
    }
    function confirmOwner() public {
        require(newOwner == msg.sender);
        owner = newOwner;
        newOwner = 0;
    }
    function withdraw_all() onlyPayloadSize(0) public {
        require(owner == msg.sender);
        owner.transfer(this.balance);
    }
}
