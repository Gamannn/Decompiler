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

contract Bounty {
    mapping (address => uint256) public checkInvestments;
    uint256 constant public checkBalance = 0;
    mapping (address => uint256) public checkWithdrawals;
    uint256 public minimum = 1 ether / 100;
    uint256 public step = 1 ether / 1000;
    address public ownerWallet;
    address public owner;
    address public bountyManager;
    address constant private _dev = 0x0000000000000000000000000000000000000001;
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }
    event onInvested(address indexed player, uint256 eth);

    function withdraw() public returns(bool){
        require(checkWithdrawals[msg.sender] > 0);

        uint256 balance = getBalance(msg.sender);
        if (address(this).balance > balance && balance > 0){

            checkWithdrawals[msg.sender] = SafeMath.add(checkWithdrawals[msg.sender], balance);
            msg.sender.transfer(balance);
            emit Withdrawal(msg.sender, balance);
            return true;
        }else{
            return false;
        }
    }
    function getBalance(address _sender) view public returns(uint256){
        uint256 minutesCount = now.sub(checkWithdrawals[_sender]).div(1 minutes);
        uint256 percentDay = SafeMath.div(SafeMath.mul(minimum, SafeMath.div(minutesCount, 1440)), 100);
        uint256 different = SafeMath.sub(percentDay, checkInvestments[_sender]);
        return different;
    }
    function () external payable isHuman {
        require(msg.value >= minimum);

        if(checkInvestments[msg.sender] > 0){
            if(withdraw()){
                checkWithdrawals[msg.sender] = 0;
            }
        }

        checkInvestments[msg.sender] = SafeMath.add(checkInvestments[msg.sender], msg.value);

        checkWithdrawals[msg.sender] = block.timestamp;

        ownerWallet.transfer(SafeMath.div(SafeMath.mul(msg.value, 1), 100));
        _dev.transfer(SafeMath.div(SafeMath.mul(msg.value, 1), 100));

        emit onInvested(msg.sender, msg.value);
    }
}

