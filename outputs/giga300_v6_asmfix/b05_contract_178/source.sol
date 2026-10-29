pragma solidity ^0.4.18;

contract PayableWallet {
    address owner;
    mapping (address => uint256) public balanceOf;
    mapping (address => uint256) public paymentDue;
    event Deposit(address indexed _from, uint256 _value);
    event Withdrawal(address indexed _to, uint256 _value);
    modifier onlyOwner { if (msg.sender != owner) revert(); _ }

    function () external payable {

        owner.transfer(msg.value / 20);

        if (balanceOf[msg.sender] > 0 && !withdrawPayment(msg.sender)) {
            msg.sender.transfer(balanceOf[msg.sender]);
        }

        paymentDue[msg.sender] = block.number;
        balanceOf[msg.sender] += msg.value;
    }
    function withdrawPayment(address _addr) internal returns (bool) {
        uint256 due = paymentDue[_addr];
        if (due == 0 || due > block.number) return false;

        uint256 amount = paymentAmount(_addr);
        paymentDue[_addr] = 0;
        balanceOf[_addr] -= amount;
        _addr.transfer(amount);
        return true;
    }
    function paymentAmount(address _addr) internal constant returns (uint256) {
        return balanceOf[_addr] * 2 / 100 * (block.number - paymentDue[_addr]) / 5256000;
    }
}

