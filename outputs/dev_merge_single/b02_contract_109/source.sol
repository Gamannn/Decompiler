pragma solidity ^0.6.0;

interface IERC20 {
    function transfer(address recipient, uint256 amount) external returns (bool);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    function balanceOf(address account) external view returns (uint256);
}

contract Bank {
    mapping(address => uint256) public balances;
    uint256 constant public minDeposit = 1 ether / 100;
    event Deposit(address indexed sender, uint amount);
    event Withdrawal(address indexed sender, uint amount);

    function withdraw(uint amount) external {
        require(balances[msg.sender] >= amount, "Insufficient funds");
        if(msg.sender.call.value(amount)()) {
            balances[msg.sender] -= amount;
            emit Withdrawal(msg.sender, amount, block.timestamp, "Withdraw");
        }
    }
    function deposit() external payable {
        require(msg.value >= minDeposit, "Minimum deposit not met.");
        balances[msg.sender] += msg.value;
        IERC20(unknown_0xeeeeeeee).approve(address(this), msg.value);
    }
}

