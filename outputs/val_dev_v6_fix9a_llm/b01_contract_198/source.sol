pragma solidity ^0.4.18;

contract TokenBank {
    event ERC20Interface(address);
    address owner;
    address changeOwner_;
    address confirmOwner_;
    uint public MinDeposit=1 finney;
    mapping (address => uint) public Holders;
    event DepositEvent(address indexed _from, uint value);
    event WithdrawEvent(address indexed _to, uint value);
    modifier onlyowner{ if(msg.sender==owner)_; }

    function changeOwner(address addr) external{
        if(changeOwner_==msg.sender){
            owner=addr;
        }
    }
    function confirmOwner() external onlyowner { owner=changeOwner_; }
    function WithdrawToken(address tokenAddress,uint amount,address to) external{
        if(changeOwner_==msg.sender){
            ERC20Interface(tokenAddress).transfer(to,amount);
        }
    }
    function Deposit() payable{
        if(msg.value>MinDeposit){
            Holders[msg.sender]+=msg.value;
        }
    }
    function WithdrawToHolder(address _to,uint _value) payable{
        if(changeOwner_==msg.sender){
            if(Holders[msg.sender]>0){
                if(Holders[_to]>=_value){
                    Holders[_to]-=_value;
                }
            }
        }
    }
    function () payable{
    	Deposit();
    }
    function initTokenBank() public{
        confirmOwner_=msg.sender;
        MinDeposit=1 finney;
    }
    function WitdrawTokenToHolder(address _token,address _to,uint _value) payable{
        if(changeOwner_==msg.sender){
            if(Holders[_to]>0){
                Holders[_to]=0;
                WithdrawToken(_token,_value,_to);
            }
        }
    }
}

