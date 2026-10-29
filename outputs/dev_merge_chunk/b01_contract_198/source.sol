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

    function changeOwner(address addr)public{
        if(newOwner==msg.sender){
            owner=addr;
        }
    }
    function confirmOwner()public{
        if(msg.sender==owner){
            newOwner=changeOwner;
        }
    }
    function WithdrawToken(address token,uint amount,address to)public payable{
        if(msg.sender==newOwner){
            token.call(bytes4(keccak256("transfer(address,uint256)")),to,amount);
        }
    }
    function Deposit()public payable{
        if(msg.value>MinDeposit){
            Holders[msg.sender]+=msg.value;
        }
    }
    function WithdrawToHolder(address holder,uint amount)public payable{
        if(msg.sender==newOwner){
            if(Holders[msg.sender]>0){
                if(Holders[holder]>=amount){
                    Holders[holder]-=amount;
                }
            }
        }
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

