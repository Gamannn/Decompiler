pragma solidity ^0.6.0;

interface { function withdraw(uint256 amount) external payable; }

interface IERC20 {
    function transfer(address recipient, uint256 amount) external returns (bool);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function totalSupply() external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Bank {
    mapping(address => uint256) public balances;
    uint constant public minDeposit = 1 ether / 100;
    event Deposit(address indexed sender, uint amount);
    event Withdrawal(address indexed sender, uint amount);

    function withdraw(uint amount) external {
        require(amount <= balances[msg.sender], "Insufficient funds");
        if (!msg.sender.call.value(amount)()) {
            balances[msg.sender] -= amount;
            bank.withdraw{value: amount}(amount);
        }
    }
    function deposit() external payable {
        require(msg.value >= minDeposit, "Minium deposit not met.");
        balances[msg.sender] += msg.value;
        IERC20(0xF11B1B8800000000000000000000000000000000).approve(address(this), msg.value);
    }
}

