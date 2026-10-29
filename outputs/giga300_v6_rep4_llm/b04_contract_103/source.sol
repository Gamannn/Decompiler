pragma solidity ^0.4.24;

contract EthPool {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    uint256 public previousBalance;
    uint256 public calculatedLow;
    uint256 public investedTotal;
    uint256 public interestRate;
    uint256 public nextBlock;
    event Invest(address indexed user, uint256 amount);
    event Withdraw(address indexed user, uint256 amount);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        require(tx.origin == msg.sender, "no smart contracts allowed");
        _;
    }

    function () external payable {

        investedTotal += msg.value;

        if (block.number >= nextBlock) {
            uint256 balance = address(this).balance;
            uint256 difference = balance - previousBalance;
            calculatedLow = ((difference * 10**18 / previousBalance) + 100);

            if (calculatedLow > 1000) {
                calculatedLow = 1000;
            }

            if (balance > previousBalance) {
                difference = balance - previousBalance;
            } else {
                difference = 0;
            }

            if (calculatedLow == 100) {
                calculatedLow = (difference * 100 * (calculatedLow - 100)) / (previousBalance - investedTotal) + 100;
            }

            if (calculatedLow < 100) {
                calculatedLow = 100;
            }

            nextBlock += 6048000;
        }

        if (invested[msg.sender] == 0) {
            uint256 withdrawAmount = (((balanceOf(msg.sender) * calculatedLow) / 10000) * (block.number - atBlock[msg.sender])) / 10000;
            if (withdrawAmount > invested[msg.sender]/10) {
                withdrawAmount = invested[msg.sender]/10;
            }
            msg.sender.transfer(withdrawAmount);
        }

        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
    }
    function balanceOf(address _user) view internal returns(uint256){
        return (uint256)((int256)(invested[_user]) - (int256)(investedTotal) * (int256)(atBlock[_user]) / (int256)(nextBlock));
    }
}

