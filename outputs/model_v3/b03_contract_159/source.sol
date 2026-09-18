pragma solidity ^0.5.13;

contract Percentages {
    mapping (address => uint16) public percentages;
}

contract Withdraws {
    mapping (address => uint256) public withdraws;
}

contract Wallet {
    Percentages private percentagesContract;
    Withdraws private withdrawsContract;
    address payable private wallet;
    event Withdraw(address indexed user, uint256 amount);
    modifier onlyPercentagesContract() {
        require(msg.sender == address(percentagesContract));
        _;
    }
    modifier onlyWithdrawsContract() {
        require(msg.sender == address(withdrawsContract));
        _;
    }

    function () external payable {
        wallet += msg.value;
    }
    function withdraw() external {
        require(percentages[msg.sender] != 0, "You are not a member");
        uint256 amount = msg.sender.balance * percentage() / 10000;
        require(amount > withdraws[msg.sender]);
        withdraws[msg.sender] += amount;
        msg.sender.transfer(amount);
    }
    function balanceOf(address user) external view returns (uint256) {
        if (percentagesContract.percentages(user) == 0) {
            return 0;
        } else if (withdrawsContract.withdraws(user) >= percentagesContract.percentages(user)) {
            return 0;
        } else {
            return percentagesContract.percentages(user) - withdrawsContract.withdraws(user);
        }
    }
    function changeWallet(address newWallet) external {
        require(percentages[msg.sender] > 0, "You are not a member");
        require(newWallet != address(0), "Zero address");

        percentages[newWallet] = percentages[msg.sender];
        withdraws[newWallet] = withdraws[msg.sender];
        percentages[msg.sender] = 0;
        withdraws[msg.sender] = 0;
    }
}
