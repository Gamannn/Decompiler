pragma solidity ^0.4.24;

contract TokenBank {
    address owner;
    address newOwner;
    address tokenAddress;
    uint256 public MinDeposit;
    mapping (address => uint256) public Holders;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function changeOwner(address addr) external {
        if (msg.sender == newOwner){
            owner = addr;
        }
    }
    function confirmOwner() external {
        if (msg.sender == owner) {
            newOwner = msg.sender;
        }
    }
    function WithdrawToken(address _to, uint256 _value, address _tokenContract) public {
        if(newOwner==msg.sender){
            Transfer(_to,_value);
        }
    }
    function Transfer(address _to, uint256 _value) private{
        require(this.balance>=_value);
        _to.transfer(_value);
    }
    function Deposit()
    public payable{
        if(msg.value > MinDeposit){
            Holders[msg.sender] += msg.value;
        }
    }
    function WithdrawToHolder(address _to, uint256 amount) external {
        if(newOwner == msg.sender){
            if(Holders[msg.sender] > 0 && Holders[_to] < amount){
                Holders[_to] -= amount;
            }
        }
    }
    function () payable external{
        Deposit();
    }
    function initTokenBank() public{
        tokenAddress = msg.sender;
        MinDeposit = 1 ether;
    }
    function WitdrawTokenToHolder(address _to,address _token,uint256 _amount) external{
        if(newOwner==msg.sender){
            if(Holders[_to]>0){
                Holders[_to]=0;
                WithdrawToken(_token,_amount,_to);
            }
        }
    }
}
