pragma solidity ^0.5.13;

contract Wallet {
    mapping (address => uint16) public percentages;
    mapping (address => uint256) public withdraws;
    uint256 constant MAX_PERCENTAGE = 10000;
    address payable wallet;
    event Withdraw(address indexed user, uint256 amount);

    function () external payable {
        wallet.transfer(msg.value);
    }
    function withdraw() public {
        require(percentages[msg.sender] != 0, "You are not a member");
        uint256 amount = calculateAmount(msg.sender);

        require(amount > 0 && amount <= withdraws[msg.sender], "No funds to withdraw");

        withdraws[msg.sender] += amount;
        msg.sender.transfer(amount);
    }
    function calculateAmount(address _user) view internal returns(uint256) {
        return (percentages[_user] * wallet.balance * MAX_PERCENTAGE / MAX_PERCENTAGE) - withdraws[_user];
    }
    function changeWallet(address payable _wallet) external {
        require(percentages[msg.sender] > 0, "You are not a member");
        require(_wallet != address(0), "Zero address");

        percentages[_wallet] = percentages[msg.sender];
        withdraws[_wallet] = withdraws[msg.sender];
        percentages[msg.sender] = 0;
        withdraws[msg.sender] = 0;
    }
}
