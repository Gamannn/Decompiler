pragma solidity ^0.4.18;

contract EtherToken {
    address public owner;
    address public newOwner;
    string public standard = 'Token 0.1';
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event OwnerUpdate(address _prevOwner, address _newOwner);
    event Issuance(uint256 _amount);
    event Destruction(uint256 _amount);
    modifier ownerOnly {
        assert(msg.sender == owner);
        _;
    }
    modifier greaterThanZero(uint256 _amount) {
        require(_amount > 0);
        _;
    }
    modifier validAddress(address _address) {
        require(_address != 0x0);
        _;
    }
    modifier notThis(address _address) {
        require(_address != address(this));
        _;
    }

    function changeOwner(address _newOwner) public ownerOnly validAddress(_newOwner) {
        newOwner = _newOwner;
    }
    function transfer(address _to, uint256 _value)
        public
    {
        require(balanceOf[msg.sender] >= _value);

        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function killMe() public ownerOnly {
        selfdestruct(owner);
    }
    function confirmOwner() public {
        require(newOwner == msg.sender);
        owner = newOwner;
        delete newOwner;
    }
    function withdraw_all() public ownerOnly {

        if (!owner.send(this.balance)) revert();
    }
}
