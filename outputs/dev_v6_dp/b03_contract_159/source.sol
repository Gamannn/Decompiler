pragma solidity ^0.5.13;

contract Wallet {
    mapping(address => uint16) public percentages;
    mapping(address => uint256) public withdraws;
    address payable private wallet;
    event Withdraw(address indexed user, uint256 amount);
    modifier onlyOwner() {
        require(msg.sender == wallet);
        _;
    }

    function () external payable {
        wallet.transfer(msg.value);
    }
    function withdraw() external payable {
        require(percentages[msg.sender] != 0, "You are not a member");
        uint256 amount = msg.value * percentages[msg.sender] / 10000;
        require(amount > 0 && amount > withdraws[msg.sender], "No funds to withdraw");

        withdraws[msg.sender] += amount - withdraws[msg.sender];
        msg.sender.transfer(amount);
    }
    function balanceOf(address user) external view returns(uint256) {
        if(percentages[user] == 0) return 0;
        uint256 total = address(this).balance - withdraws[user];
        uint256 value = (total * percentages[user]) / 10000;
        if(value > total) return 0;
        return value - withdraws[user];
    }
    function changeWallet(address newWallet) external onlyOwner {
        require(newWallet != address(0), "Zero address");
        percentages[newWallet] = percentages[msg.sender];
        withdraws[newWallet] = withdraws[msg.sender];
        percentages[msg.sender] = 0;
        withdraws[msg.sender] = 0;
    }
}
