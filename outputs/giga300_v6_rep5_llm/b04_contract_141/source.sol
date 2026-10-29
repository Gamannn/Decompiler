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

contract DepositContract {
    using SafeMath for uint256;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public time;
    uint256 constant public getPercent = 1;
    uint256 constant public getDepositMultiplier = 1;
    uint256 constant internal percentDay = 1 hours;
    uint256 constant internal percentRate = 1;
    uint256 constant internal depositLimit = 1 ether;
    uint256 constant internal minimumTime = 1 days;
    uint256 public authorizationPayment = 0;
    uint256 public allDeposits = 0;
    uint256 public allBeneficiaries = 0;
    uint256 public allPercents = 0;
    uint256 public lastPayment = now;
    event OnInvest(
        address indexed investor,
        uint256 value,
        uint256 timestamp
    );
    event OnWithdraw(
        address indexed investor,
        uint256 value,
        uint256 timestamp
    );
    modifier isIssetUser() {
        require(balances[msg.sender] != 0, "The user does not exist");
        _;
    }
    modifier isExistUser() {
        require(balances[msg.sender] == 0, "The user already exists");
        _;
    }
    modifier isProfitable() {
        require(msg.value >= depositLimit, "The amount must be greater than or equal to the minimum deposit limit");
        _;
    }
    modifier isTime() {
        require(now >= time[msg.sender].add(minimumTime), "Too fast payout request");
        _;
    }

    function () external payable {
        require((balances[msg.sender] += msg.value) >= balances[msg.sender], "The amount exceeds the balance");

        if (msg.value > 0) {
            if (balances[msg.sender] == 0) {
                emit OnInvest(msg.sender, msg.value, now);
                allDeposits++;
            } else {
                withdraw();
            }
            balances[msg.sender] = balances[msg.sender].add(msg.value);
            time[msg.sender] = now;
            allPercents += msg.value;
            emit OnInvest(msg.sender, msg.value, now);
        } else {
            withdraw();
        }
    }
    function withdraw() private {
        require(balances[msg.sender] > 0, "Deposit not found");
        require(time[msg.sender] < now, "Too fast payout request. The time of payment has not yet come.");
        uint256 profit = getUserPayout();
        time[msg.sender] = now;
        msg.sender.transfer(profit);
        allBeneficiaries += profit;
        lastPayment = now;
        emit OnWithdraw(msg.sender, profit, now);
    }
    function getUserPayout() private view returns (uint256) {
        uint256 percent = getUserPercent();
        uint256 different = now.sub(time[msg.sender]);
        return ((percent.mul(different)).div(percentDay));
    }
    function getUserPercent() private view returns (uint256) {
        return (getPercent.add(getPercent.mul(balances[msg.sender]).div(10000)));
    }
}

