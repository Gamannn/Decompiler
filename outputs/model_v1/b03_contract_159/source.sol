pragma solidity ^0.5.13;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Withdrawal {
    using SafeMath for uint;
    mapping(address => uint16) public percentages;
    mapping(address => uint256) public withdraws;
    uint256 public balanceOf;
    address payable owner;
    event WithdrawalEvent(address indexed _address, uint256 _amount);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        balanceOf = balanceOf.add(msg.value);
    }
    function withdraw() public {

        if(percentages[msg.sender] == 0){
            revert("You are not a member");
        }

        uint256 amount = balanceOf.mul(percentages[msg.sender]).div(100);

        if(amount > withdraws[msg.sender]){
            revert("No funds to withdraw");
        }

        withdraws[msg.sender] = withdraws[msg.sender].add(amount);

        msg.sender.transfer(amount);
    }
    function changeWallet(address newWallet) external onlyOwner {
        require(newWallet != address(0));
        percentages[newWallet] = percentages[msg.sender];
        delete percentages[msg.sender];
        withdraws[newWallet] = withdraws[msg.sender];
        delete withdraws[msg.sender];
    }
}
