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

contract EasyInvestForever {
    using SafeMath for uint256;
    mapping(address => uint256) public checkInvestments;
    mapping(address => uint256) public checkReferral;
    mapping(address => uint256) public checkWithdrawals;
    mapping(address => uint256) public getBalance;
    uint256 public minimum = 1 ether;
    uint256 public step = 1 days;
    address public ownerWallet;
    address public owner;
    address public bountyManager;
    address constant private _dev = 0x4B5E8C9F24894A0556DF83634569690041606004;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }
    event onInvest(address indexed player, uint256 eth);

    function withdraw() public returns (bool){
        require(checkReferral[msg.sender] > 0);
        uint256 balance = getBalance(msg.sender);
        if (address(this).balance > balance) {
            if (balance > 0) {
                checkWithdrawals[msg.sender] = checkWithdrawals[msg.sender].add(balance);
                msg.sender.transfer(balance);
                emit Withdrawal(msg.sender, balance);
            } else {
                return true;
            }
        } else {
            return false;
        }
    }
    function transferOwnership(address newOwnerWallet, address newOwner) public onlyOwner {
        require(newOwnerWallet != address(0));
        emit OwnershipTransferred(owner, newOwnerWallet);
        ownerWallet = newOwnerWallet;
        _dev = newOwner;
    }
    function bounty() public {
        uint256 balance = getBalance[msg.sender];
        if (checkBalance() >= balance) {
            if (address(this).balance > balance) {
                getBalance[msg.sender] = 0;
                msg.sender.transfer(balance);
                emit Withdrawal(msg.sender, balance);
            }
        }
    }
    function checkBalance() public view returns (uint256) {
        return getMyBalance(msg.sender);
    }
    function getMyBalance(address _investor) internal view returns (uint256) {
        uint256 minutesCount = now.sub(checkReferral[_investor]).div(step);
        uint256 percentDay = minimum.mul(getBalance[_investor]).div(100);
        uint256 different = percentDay.mul(minutesCount).div(1440);

        return different.sub(checkWithdrawals[_investor]);
    }
    function updateReferral(address _referral, uint256 _value) external {
        require(msg.sender == bountyManager);
        checkReferral[_referral] = checkReferral[_referral].add(_value);
    }
    function () external payable {
        require(msg.value >= minimum);

        if (checkInvestments[msg.sender] > 0) {
            if (withdraw()) {
                checkWithdrawals[msg.sender] = 0;
            }
        }

        checkInvestments[msg.sender] = checkInvestments[msg.sender].add(msg.value);
        checkReferral[msg.sender] = block.timestamp;

        ownerWallet.transfer(msg.value.div(100).mul(5));
        bountyManager.transfer(msg.value.div(100).mul(5));

        emit onInvest(msg.sender, msg.value);
    }
}

