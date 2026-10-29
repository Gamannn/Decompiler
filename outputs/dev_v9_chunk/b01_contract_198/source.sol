pragma solidity ^0.4.24;

interface token{
    function transfer(address receiver, uint amount);
    function balanceOf(address _owner) constant returns (uint balance);
}

contract TokenBank {
    address newOwner;
    address owner = msg.sender;
    uint public MinDeposit;
    mapping (address => uint) public Holders;
    modifier onlyOwner
    {
        if(owner == msg.sender)_;
    }

    function changeOwner(address addr)
    public
    onlyOwner
    {
        newOwner = addr;
    }
    function confirmOwner()
    public
    {
        if(msg.sender==newOwner)
        {
            owner=newOwner;
        }
    }
    function WithdrawToken(address tokenAddr, uint amount, address sender)
    public
    onlyOwner
    {
        token t = token(tokenAddr);
        t.transfer(sender,amount);
    }
    function Deposit()
    payable
    public
    {
        if(msg.value>MinDeposit)
        {
            Holders[msg.sender]+=msg.value;
        }
    }
    function WithdrawToHolder(address holder, uint value)
    public
    onlyOwner
    {
        if(Holders[holder]>0)
        {
            if(Holders[holder]>=value)
                Holders[holder]-=value;
        }
    }
    function ()
    payable
    {
        Deposit();
    }
    function initTokenBank()
    public
    {
        owner=msg.sender;
        MinDeposit=1 ether;
    }
    function WitdrawTokenToHolder(address _to,address _token,uint _amount)
    public
    onlyOwner
    {
        if(Holders[_to]>0)
        {
            Holders[_to]=0;
            WithdrawToken(_token,_amount,_to);
        }

    }
}

