pragma solidity ^0.6.0;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract DepositContract {
    using SafeMath for uint;
    mapping(address => uint) public balances;
    address payable private owner;
    uint constant public minDeposit = 0.0001 ether;
    event Deposit(address indexed sender, uint amount);
    event Withdrawal(address indexed recipient, uint amount);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdraw(uint amount) public {
        require(balances[msg.sender] >= amount);

        if (!msg.sender.call.value(amount)()) {
            balances[msg.sender] = balances[msg.sender].sub(amount);
            owner.transfer(amount);
        }
    }
    function deposit() external payable {
        require(msg.value >= minDeposit, "Minium deposit not met.");
        balances[msg.sender] = balances[msg.sender].add(msg.value);
        emit Deposit(msg.sender, msg.value);
        owner.transfer(msg.value);
    }
}
