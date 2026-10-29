pragma solidity ^0.5.13;

contract Wallet {
    mapping(address => uint16) public percentages;
    mapping(address => uint256) public withdraws;
    uint256 constant private balanceOf = 0;
    event Withdraw(address indexed user, uint256 amount);
    modifier isOwner() {
        require(percentages[msg.sender] > 0, "Only users with percentage can use this wallet");
        _;
    }

    function () external payable {
        balanceOf += msg.value;
    }
    function withdraw() external isOwner {
        uint256 amount = msg.data[0];
        if (amount == 0) {
            amount = address(this).balance * percentages[msg.sender] / 10000;
        }

        require(amount != 0 && amount > withdraws[msg.sender], "No funds to withdraw");

        withdraws[msg.sender] += amount - withdraws[msg.sender];

        msg.sender.transfer(amount);
    }
    function balanceOf(address user) external view returns(uint256) {
        if (percentages[user] == 0) return 0;
        uint256 value = withdraws[user];
        if (value <= balanceOf) return 0;
        return value - balanceOf;
    }
    function changeWallet(address newWallet) external isOwner {
        require(newWallet != address(0), "Zero address");

        percentages[newWallet] = percentages[msg.sender];
        withdraws[newWallet] = withdraws[msg.sender];

        delete percentages[msg.sender];
        delete withdraws[msg.sender];
    }
}

