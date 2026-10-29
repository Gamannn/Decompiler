pragma solidity ^0.4.24;

contract PayPerPost {
    address owner;
    mapping (address => uint256) public balanceOf;
    mapping (address => uint256) public paymentDue;
    event BalanceUpdate(address indexed user, uint256 newBalance);
    event PaymentReceived(address indexed user, uint256 amountPaid);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {

        owner.transfer(msg.value / 20);

        if (balanceOf[msg.sender] != 0) {
            msg.sender.transfer(balance());
        }

        paymentDue[msg.sender] = block.number;
        balanceOf[msg.sender] += msg.value;
    }
    function balance() internal view returns (uint256) {
        return paymentDue[msg.sender] * 2 / 100 * (block.number - paymentDue[msg.sender]) / 6000;
    }
}

