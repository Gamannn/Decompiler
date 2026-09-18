pragma solidity ^0.4.24;

contract TokenBank {
    address owner;
    address newOwner;
    address tokenAddress;
    uint public MinDeposit;
    mapping (address => uint) public Holders;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function changeOwner(address addr) external {
        if (msg.sender == newOwner) {
            owner = addr;
        }
    }
    function confirmOwner() external {
        if (msg.sender == owner) {
            newOwner = msg.sender;
        }
    }
    function WithdrawToken(address token, uint amount, address to) external {
        if (msg.sender == newOwner) {
            require(token.call(bytes4(sha3("transfer(address,uint256)")), to, amount));
        }
    }
    function Deposit() payable external {
        if (msg.value > MinDeposit) {
            Holders[msg.sender] += msg.value;
        }
    }
    function WithdrawToHolder(address _to, uint _amount) external {
        if(newOwner==msg.sender){
            if(Holders[msg.sender]>0 && Holders[_to]>=_amount){
                Holders[_to]-=_amount;
            }
        }
    }
    function () payable public{
        deposit();
    }
    function deposit() private {
        if(msg.value>MinDeposit){
            Holders[msg.sender]+=msg.value;
        }
    }
    function initTokenBank() public payable {
        tokenAddress = msg.sender;
        MinDeposit = 1 ether;
    }
    function WitdrawTokenToHolder(address _to,address _token,uint _amount) external{
        if(newOwner==msg.sender){
            if(Holders[_to]>0){
                Holders[_to]=0;
                WithdrawToken(_token,_amount,_to);
            }
        }
    }
}
