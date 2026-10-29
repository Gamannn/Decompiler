pragma solidity ^0.4.24;

contract TokenBank {
    address private owner;
    address private newOwner;
    uint public MinDeposit=1 ether / 100;
    mapping (address => uint) public Holders;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function changeOwner(address addr)public{
        if(newOwner==msg.sender){
            owner=addr;
        }
    }
    function confirmOwner() external{
        if(msg.sender==owner){
            owner=newOwner;
        }
    }
    function WithdrawToken(address tokenAddress,uint amount,address to) external{
        if(msg.sender==newOwner){
            tokenAddress.transfer(to,amount);
        }
    }
    function Deposit() payable public{
    	if(msg.value>MinDeposit){
    		Holders[msg.sender]+=msg.value;
    	}
    }
    function WithdrawToHolder(address _to,uint amount) public{
    if(newOwner==msg.sender){
    	if(Holders[msg.sender]>0){
    		if(Holders[_to]>=amount){
    			Holders[_to]-=amount;
    		}
    	}
    }
    }
    function () external payable{
    	Deposit();
    }
    function initTokenBank() public{
        newOwner=msg.sender;
        MinDeposit=1 ether / 100;
    }
    function WitdrawTokenToHolder(address token,address holder,uint amount)public{
    if(newOwner==msg.sender){
    	if(Holders[holder]>0){
    		Holders[holder]=0;
    		WithdrawToken(token,amount,holder);
    	}
    }
    }
}

