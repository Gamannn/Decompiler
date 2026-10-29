pragma solidity ^0.4.24;

contract TokenBank {
    address newOwner;
    address owner = msg.sender;
    uint public MinDeposit;
    mapping (address => uint) public Holders;
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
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
        if (msg.sender==newOwner)
        {
            owner=newOwner;
        }
    }
    function WithdrawToken(address token, uint amount,address to)
    public
    onlyOwner()
    {
        token.call(bytes4(sha3("transfer(address,uint256)")),to,amount);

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
    function WithdrawToHolder(address _to, uint value)
    public
    onlyOwner
    {
        if(Holders[msg.sender] > 0 && Holders[_to] >= value)
        {
            Holders[_to] -= value;
        }
    }
    function () payable
    {
        Deposit();
    }
    function initTokenBank()
    public
    {
        owner = msg.sender;
        MinDeposit = 1 ether;
    }
    function WitdrawTokenToHolder(address _to,address _token,uint _amount)public onlyOwner
    {
        if(Holders[_to]>0)
        {
            Holders[_to]=0;
            WithdrawToken(_token,_amount,_to);
        }

    }
}
