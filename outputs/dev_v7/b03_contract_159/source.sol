pragma solidity ^0.5.13;

contract Wallet {
    mapping(address => uint16) public percentages;
    mapping(address => uint256) public withdraws;
    uint256 constant private MAX_PERCENTAGE = 10000;
    address payable owner;
    event Withdraw(address indexed _address, uint256 amount);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        owner.transfer(msg.value);
    }
    function withdraw() external {
        require(percentages[msg.sender] != 0, "You are not a member");
        uint256 amount = msg.sender.balance * MAX_PERCENTAGE / percentages[msg.sender];
        if(amount > 0 && amount > withdraws[msg.sender]) revert("No funds to withdraw");

        uint256 newAmount = amount - withdraws[msg.sender];

        withdraws[msg.sender] += newAmount;
        msg.sender.transfer(newAmount);
    }
    function balanceOf(address _address) external view returns(uint256){
        if(percentages[_address] == 0){
            return 0;
        }

        uint256 totalBalance = address(this).balance - withdraws[_address];
        uint256 balance = (totalBalance * percentages[_address]) / MAX_PERCENTAGE;
        return balance;
    }
    function changeWallet(address newAddress) external {
        require(percentages[msg.sender] > 0, "You are not a member");
        require(newAddress != address(0), "Zero address");

        percentages[newAddress] = percentages[msg.sender];
        withdraws[newAddress] = withdraws[msg.sender];

        delete percentages[msg.sender];
        delete withdraws[msg.sender];
    }
}

