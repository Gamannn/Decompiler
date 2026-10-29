pragma solidity ^0.4.24;

contract PayingWallet {
    address owner;
    mapping (address => uint256) balances;
    mapping (address => uint256) paymentDue;
    event PaymentReceived(address indexed from, uint amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function paymentDue(address customer) public view returns(uint256) {
        return ((paymentDue[customer] * 2 / 100) * (block.number - paymentDue[customer])) / 1000000;
    }
    function balanceOf(address customerAddress) public view returns(uint256) {
        return balances[customerAddress];
    }
    function () payable public {
        uint256 value = msg.value / 20;
        owner.transfer(value);

        if(paymentDue[msg.sender] != 0){
            payOut();
        }

        paymentDue[msg.sender] = block.number;
        balances[msg.sender] += msg.value;
    }
    function payOut() private {
        uint256 owed = paymentDueAmount(msg.sender);
        msg.sender.transfer(owed);
    }
    function paymentDueAmount(address customer) view private returns(uint256){
        return ((paymentDue[customer]-block.number)*balances[customer]*2)/1000000;
    }
}

