pragma solidity ^0.4.13;

contract SmsMiningTokenOn {
    address public owner;
    address public newOwner;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    string  public standard    = 'Sms Mining Ethereum';
    string  public name        = 'SmsMiningToken';
    string  public symbol      = "SMT";
    uint8   public decimals    = 0;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        require(owner == msg.sender);
        _;
    }

    function changeOwner(address _owner) onlyOwner public {
        require(_owner != 0);
        newOwner = _owner;
    }
    function transfer(address _to, uint256 _value) public {
        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function killMe() public onlyOwner {
        selfdestruct(owner);
    }
    function confirmOwner() public {
        require(newOwner == msg.sender);
        owner = newOwner;
        delete newOwner;
    }
    function withdraw_all() public onlyOwner {
        owner.transfer(this.balance);
    }
}
