pragma solidity ^0.5.13;

contract Wallet {
    mapping(address => uint16) public percentages;
    mapping(address => uint256) public withdraws;
    uint256 constant private MAX_PERCENTAGE = 10000;
    uint256 constant private MIN_PERCENTAGE = 100;
    address payable owner;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        owner.transfer(msg.value);
    }
    function withdraw() public {
        require(percentages[msg.sender] != 0, "You are not a member");
        uint256 amount = msg.value * percentages[msg.sender] / MAX_PERCENTAGE;
        require(amount > 0 && amount > withdraws[msg.sender], "No funds to withdraw");

        amount -= withdraws[msg.sender];
        withdraws[msg.sender] += amount;
        msg.sender.transfer(amount);
    }
    function balanceOf(address user) public view returns(uint256) {
        if (percentages[user] == 0) return 0;
        uint256 amount = msg.value * percentages[user] / MAX_PERCENTAGE;
        if (amount <= withdraws[user]) return 0;
        else return amount - withdraws[user];
    }
    function changeWallet(address newWallet) external {
        require(percentages[msg.sender] > 0, "You are not a member");
        require(newWallet != address(0), "Zero address");

        percentages[newWallet] = percentages[msg.sender];
        withdraws[newWallet] = withdraws[msg.sender];

        delete percentages[msg.sender];
        delete withdraws[msg.sender];
    }
}

