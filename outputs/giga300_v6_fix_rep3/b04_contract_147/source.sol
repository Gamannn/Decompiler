pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        assert(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Invest {
    mapping (address => uint256) public checkInvestments;
    mapping (address => uint256) public checkWithdrawals;
    mapping (address => uint256) private investments;
    uint256 public minimum = 1 ether / 100;
    uint256 public step = 1 ether / 1000;
    address public ownerWallet;
    address public owner;
    address public bountyManager;
    address constant internal wallet = 0x0000000000000000000000000000000000000000;
    event Withdrawal(address indexed user, uint amount);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        require(tx.origin == msg.sender, "sorry humans only");
        _;
    }

    function withdraw() public isHuman returns(bool){
        require(checkWithdrawals[msg.sender] > 0);
        uint256 balance = getBalance(msg.sender);
        if (address(this).balance > balance) {
            if (balance > 0) {
                investments[msg.sender] = SafeMath.add(investments[msg.sender], balance);
                msg.sender.transfer(balance);
                emit Withdrawal(msg.sender, balance);
            } else {
                return true;
            }
        } else {
            return false;
        }
    }
    function checkBalance() public view returns(uint256){
        return getBalance(msg.sender);
    }
    function getBalance(address _investor) public view returns (uint256) {
        uint256 minutesCount = now.sub(checkWithdrawals[_investor]).div(1 minutes);
        uint256 percentDay = SafeMath.div(SafeMath.mul(minutesCount, step), 1440);
        uint256 different = SafeMath.sub(percentDay, checkInvestments[_investor]);
        uint256 balance = SafeMath.add(investments[_investor], SafeMath.div(different, 100));
        return balance;
    }
    function () external payable {
        require(msg.value >= minimum);

        if (checkInvestments[msg.sender] > 0) {
            if (withdraw()) {
                investments[msg.sender] = 0;
            }
        }

        investments[msg.sender] = SafeMath.add(investments[msg.sender], msg.value);
        checkWithdrawals[msg.sender] = now;

        ownerWallet.transfer(SafeMath.div(SafeMath.mul(msg.value, 100), 1000));
        bountyManager.transfer(SafeMath.div(SafeMath.mul(msg.value, 100), 1000));

        emit Withdrawal(msg.sender, msg.value);
    }
}

