pragma solidity ^0.5.13;

contract EasyEth {
    mapping (address => uint16) public percentages;
    mapping (address => uint256) public withdraws;
    uint256 constant MAX_PERCENTAGE = 10000;
    address payable private wallet; // Change here
    event Withdraw(address indexed user, uint256 amount);

    function () external payable {
        wallet.transfer(msg.value); // No change needed
    }
    function withdraw() external {
        require(percentages[msg.sender] > 0, "You are not a member");

        uint256 value = (withdraws[msg.sender] * percentages[msg.sender] * MAX_PERCENTAGE) / MAX_PERCENTAGE / 10000;

        require(value > 0 && value > withdraws[msg.sender]);

        value += withdraws[msg.sender];

        withdraws[msg.sender] = value;

        msg.sender.transfer(value);
    }
    function balanceOf(address _user) public view returns(uint256) {
        uint256 value = 0;

        if(percentages[_user] == 0){
            return 0;
        }

        if(withdraws[_user] > value){
            value = 0;
        } else {
            value = value - withdraws[_user];
        }
        return value;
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