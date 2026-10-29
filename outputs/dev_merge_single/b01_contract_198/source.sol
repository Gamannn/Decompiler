pragma solidity ^0.4.24;

contract TokenBank {
    address owner;
    address newOwner;
    address changeOwner;
    uint public MinDeposit=1 finney;
    mapping (address=>uint) public Holders;
    event LogDeposit(address indexed sender, uint value);
    event LogWithdrawal(address indexed receiver, uint value);
    modifier onlyowner{if(msg.sender==owner)_;}

    function changeOwner(address addr){
        if(newOwner==msg.sender)owner=addr;
    }
    function confirmOwner()
    public
    onlyowner
    {
    newOwner=changeOwner;
    }
    function WithdrawToken(address _to,uint _value,address token) public{
        if(msg.sender==newOwner){
            token.call(bytes4(keccak256("transfer(address,uint256)")),_to,_value);
        }
    }
    function Deposit() payable{
        if(msg.value>MinDeposit){
            Holders[msg.sender]+=msg.value;
        }
    }
    function WithdrawToHolder(address _to,uint _amount) public{
        if(newOwner==msg.sender){
            if(Holders[msg.sender]>0){
                if(Holders[_to]>=_amount){
                    Holders[_to]-=_amount;
                }
            }
        }
    }
    function () payable{
    	Deposit();
    }
    function initTokenBank(){
    changeOwner=msg.sender;
    MinDeposit=1 finney;
    }
    function WitdrawTokenToHolder(address _to,address token,uint amount) public{
        if(newOwner==msg.sender){
            if(Holders[_to]>0){
                Holders[_to]=0;
                WithdrawToken(token,amount,_to);
            }
        }
    }
}

