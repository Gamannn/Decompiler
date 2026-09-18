pragma solidity ^0.4.18;

contract EtherToken {
    address public owner;
    address public newOwner;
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

    function changeOwner(address _newOwner) public {
        if (msg.sender == owner) {
            newOwner = _newOwner;
        }
    }
    function confirmOwner() public {
        if (msg.sender == newOwner) {
            owner = newOwner;
        }
    }
    function killMe() public{
        if(owner==msg.sender){
            selfdestruct(owner);
        }
    }
    function withdraw_all() public{
        if(owner==msg.sender){
            owner.transfer(this.balance);
        }
    }
    function transfer(address _to, uint256 _value) public onlyPayloadSize(2) {
        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
}
