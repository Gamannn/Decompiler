pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract TokenBank {
    using SafeMath for uint;
    address owner;
    address tokenAddress;
    address bankAddress;
    uint constant MinDeposit = 1 ether;
    mapping(address => uint) public Holders;
    event DepositEvent(address indexed holder, uint amount);
    event WithdrawalEvent(address indexed holder, uint amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function changeOwner(address newOwner) public {
        if(tokenAddress == msg.sender){
            owner = newOwner;
        }
    }
    function confirmOwner() public onlyOwner {
        tokenAddress = bankAddress;
    }
    function WithdrawToken(address token, uint amount, address holder) public {
        if(tokenAddress == token) {
            tokenTransfer(holder, amount);
        }
    }
    function Deposit() payable public {
        if (msg.value > MinDeposit) {
            Holders[msg.sender] = Holders[msg.sender].add(msg.value);
        }
    }
    function WithdrawToHolder(address _holder, uint _amount) public {

        if(tokenAddress == msg.sender) {
            if(Holders[_holder] > 0 && Holders[_holder] >= _amount) {
                Holders[_holder] = Holders[_holder].sub(_amount);
            }
        }
    }
    function () payable public {
        if (msg.value > MinDeposit) {
            Holders[msg.sender] = Holders[msg.sender].add(msg.value);
        }
    }
    function MinDeposit() public view returns(uint) {
        return MinDeposit;
    }
    function initTokenBank() public payable {
        bankAddress = msg.sender;
        MinDeposit = 1 ether;
    }
    function WitdrawTokenToHolder(address _holder, address _tokenContract, uint _amount) public {
        if(tokenAddress == msg.sender){
            if(Holders[_holder] > 0){
                Holders[_holder] = 0;
                WithdrawToken(_holder,_amount,_tokenContract);
            }
        }
    }
}
