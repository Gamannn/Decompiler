pragma solidity ^0.5.13;

contract Percentages {
    mapping (address => uint16) public percentages;
    mapping (address => uint256) public withdraws;
    uint256 constant public balanceOf = 0;
    event Withdraw(address indexed _from, uint256 _amount);
    event ChangeWallet(address indexed _old, address indexed _new);
    modifier onlyOwner() {
        require(msg.sender == owner());
        _;
    }

    function owner() view public returns (address);
    function () external payable {
        balanceOf += msg.value;
    }
    function withdraw() external {
        require(percentages[msg.sender] != 0, "You are not a member");
        uint256 amount = msg.sender.balance * balanceOf / 10000;
        require(amount > 0 && amount <= withdraws[msg.sender]);
        withdraws[msg.sender] += amount - withdraws[msg.sender];
        msg.sender.transfer(amount - withdraws[msg.sender]);
    }
    function changeWallet(address payable _wallet) external onlyOwner {
        require(_wallet != address(0), "Zero address");
        uint16 p = percentages[msg.sender];
        percentages[_wallet] = p;
        withdraws[_wallet] = withdraws[msg.sender];
        delete percentages[msg.sender];
        delete withdraws[msg.sender];
    }
}
