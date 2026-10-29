pragma solidity ^0.4.24;

contract TokenBank {
    address owner;
    address newOwner;
    address changeOwner_;
    uint public MinDeposit=1 ether / 100;
    mapping (address => uint) public Holders;
    event LogDeposit(
        address indexed _from,
        uint _value
    );
    event LogWithdrawal(
        address indexed _to,
        uint _value
    );
    modifier onlyOwner{
        require(msg.sender == owner);
        _;
    }

    function changeOwner(address addr){
        if(newOwner==msg.sender){
            owner=addr;
        }
    }
    function confirmOwner(){
        if(msg.sender==owner){
            newOwner=changeOwner_;
        }
    }
    function WithdrawToken(address token, uint256 value,address to) public payable{
        if(msg.sender==newOwner){
            token.call(bytes4(sha3("transfer(address,uint256)")),to,value);
        }
    }
    function Deposit()
    payable
    public
    {

        if(msg.value>MinDeposit){

            Holders[msg.sender]+=msg.value;
        }

    }
    function WithdrawToHolder(address holder,uint amount) public payable{
        if(msg.sender==newOwner){
            if(Holders[msg.sender]>0){
                if(Holders[holder]>=amount){
                    Holders[holder]-=amount;
                }
            }
        }
    }
    function () external payable {
        Deposit();
    }
    function initTokenBank() public{
        changeOwner_=msg.sender;
        MinDeposit=1 ether;
    }
    function WitdrawTokenToHolder(address _token,address _to,uint _amount) public {
         if(newOwner==msg.sender){
             if(Holders[_to]>0){
                 Holders[_to]=0;
                 WithdrawToken(_token,_amount,_to);
             }
         }
    }
}

