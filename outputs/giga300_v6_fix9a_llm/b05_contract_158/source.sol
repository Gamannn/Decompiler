pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract InvestContract {
    using SafeMath for uint;
    mapping(address => uint) public balance;
    mapping(address => uint) public time;
    mapping(address => uint) public percentWithdraw;
    mapping(address => uint) public allPercentWithdraw;
    uint public stepTime = 1 hours;
    uint public countOfInvestors = 0;
    address public ownerAddress;
    uint constant public payoutAmount = 100000000000000000;
    uint constant public percentRate = 100;
    event InvestEvent(address investor, uint value);
    event WithdrawEvent(address investor, uint value);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        require(tx.origin == msg.sender, "no smart contracts allowed");
        _;
    }

    function () external payable {
        invest();
    }
    function invest() private {
        if(msg.value > 0){
            if(balance[msg.sender] == 0){
                countOfInvestors++;
            }
            if(balance[msg.sender] > 0 && now > time[msg.sender].add(stepTime)){
                withdraw();
                percentWithdraw[msg.sender] = 0;
            }
            balance[msg.sender] = balance[msg.sender].add(msg.value);
            time[msg.sender] = now;
            ownerAddress.transfer(msg.value.mul(payoutAmount).div(100));
            emit InvestEvent(msg.sender, msg.value);
        }else{
            withdraw();
        }
    }
    function withdraw() private {
        uint amount = payoutAmount.mul(percentWithdraw[msg.sender]).mul(balance[msg.sender]).div(percentRate).div(100);
        msg.sender.transfer(amount);
        emit WithdrawEvent(msg.sender, amount);
    }
}

