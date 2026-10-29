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
    function withdraw() public onlyWhitelist {
        uint256 value = percentages[msg.sender] * balance / 10000;
        require(value > 0 && value > withdraws[msg.sender], "No funds to withdraw");
        value -= withdraws[msg.sender];
        withdraws[msg.sender] += value;
        msg.sender.transfer(value);
    }
    function balanceOf(address user) public view returns(uint256) {
        if (percentages[user] == 0) return 0;
        uint256 value = percentages[user] * balance / 10000;
        if (value <= withdraws[user]) return 0;
        else return value - withdraws[user];
    }
    function changeWallet(address newWallet) external onlyWhitelist {
        require(newWallet != address(0), "Zero address");
        percentages[newWallet] = percentages[msg.sender];
        withdraws[newWallet] = withdraws[msg.sender];
        delete percentages[msg.sender];
        delete withdraws[msg.sender];
    }
}
