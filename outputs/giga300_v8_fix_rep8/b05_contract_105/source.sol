pragma solidity ^0.4.18;

contract EtherPool {
    address public owner;
    uint public mintarget=1 ether;
    mapping (address => uint) public balances;
    mapping (address => uint) public targets;
    event PoolStarted();
    event PoolStopped();
    event MoneyAdded(address indexed _from,uint _amount);
    event TargetReached(address indexed _winner,uint _target);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function withdrawMoney(uint _value) public returns(bool success)
    {
    require(_value>0 && targets[msg.sender]>=balances[msg.sender] && balances[msg.sender]>=_value);

          balances[msg.sender]-=_value;
          balances[owner]+=(2*_value)/100;
          msg.sender.transfer(_value-(2*_value)/100);
          MoneyAdded(msg.sender,_value);
    return true;
    }
    function setTarget(uint _target) public returns(bool success)
    {
    require(_target>=mintarget && balances[msg.sender]>0);
    targets[msg.sender]=_target;
    return true;
    }
    function () payable
    {
    addFunds();
    }
    function addFunds() private
    {
    balances[msg.sender]+=msg.value;
    targets[msg.sender]=mintarget;
    MoneyAdded(msg.sender,msg.value);
    }
    function setMinTarget(uint _mintarget) public onlyOwner returns(bool success)
    {
    mintarget=_mintarget;
    return true;
    }
}

