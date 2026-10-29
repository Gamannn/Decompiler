pragma solidity ^0.5.13;

contract Dividend {
    mapping(address => uint16) public percentages;
    mapping(address => uint256) public withdraws;
    uint256 private balance = 0; // Removed 'constant' keyword
    address payable wallet;
    modifier onlyWhitelist() {
        require(percentages[msg.sender] > 0);
        _;
    }

    function () external payable {
        balance += msg.value;
    }
    function withdraw() external onlyWhitelist {
        uint256 value = balance * percentages[msg.sender] / 10000;
        require(value > 0 && value > withdraws[msg.sender]);
        withdraws[msg.sender] += value - (value % 1 ether);
        msg.sender.transfer(value - (value % 1 ether));
    }
    function balanceOf(address user) public view returns(uint256 amount) {
        if (percentages[user] == 0) return 0;
        amount = balance - withdraws[user];
        if (amount <= withdraws[user]) return 0;
        amount -= withdraws[user];

        return amount * percentages[user] / 10000;
    }
    function changeWallet(address newWallet) external onlyWhitelist {
        require(newWallet != address(0), "Zero address");
        percentages[newWallet] = percentages[msg.sender];
        withdraws[newWallet] = withdraws[msg.sender];
        delete percentages[msg.sender];
        delete withdraws[msg.sender];
    }
}
