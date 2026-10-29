pragma solidity ^0.4.25;

library SafeMath {

    function mul(uint256 a, uint256 b)
        internal
        pure
        returns (uint256 c)
    {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        require(c / a == b);
        return c;
    }

    function sub(uint256 a, uint256 b)
        internal
        pure
        returns (uint256)
    {
        require(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b)
        internal
        pure
        returns (uint256 c)
    {
        c = a + b;
        require(c >= a);
        return c;
    }
}

contract EasyInvestForever {
    using SafeMath for uint256;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public time;
    uint256 constant public startRate = 1000000000000000000;
    uint256 constant public depositAmount = 0.01 ether;
    uint256 constant public contractDuration = 1 years;
    uint256 constant public contractStart = 1554009600;
    uint256 constant public contractEnd = 1585545600;
    uint256 constant public maxBeneficiaries = 10000;
    uint256 constant public minBalanceForWithdrawal = 0.001 ether;
    uint256 public getPercent = 100;
    uint256 public getDepositMultiplier = 100;
    uint256 public allDeposits = 0;
    uint256 public allPercents = 0;
    uint256 public lastPayment = 0;
    uint256 public allBeneficiaries = 0;
    uint256 public authorizationPayment = 0;
    event Deposit(
        address indexed user,
        uint256 amount,
        uint256 time
    );
    event Withdraw(
        address indexed user,
        uint256 amount,
        uint256 time
    );
    modifier isIssetUser() {
        require(balances[msg.sender] > 0, "Deposit not found");
        _;
    }
    modifier timeLimit() {
        require(now >= contractStart && now <= contractEnd, "Contract closed");
        _;
    }

    function()
        external
        payable
    {
        require(balances[msg.sender] + msg.value >= balances[msg.sender]);
        pay();
        if(msg.value > 0){
            if(balances[msg.sender] == 0){
                emit Deposit(msg.sender, msg.value, block.timestamp);
                allBeneficiaries++;
            }
            if(getPayout() > 0){
                withdraw();
            }
            balances[msg.sender] = balances[msg.sender].add(msg.value);
            time[msg.sender] = block.timestamp;
            allDeposits += msg.value;
            emit Deposit(msg.sender, msg.value, block.timestamp);
        } else {
            withdraw();
        }
    }
    function pay()
        private
    {
        if(msg.value > 0){
            if(balances[msg.sender] == 0){
                emit Deposit(msg.sender, msg.value, block.timestamp);
                allBeneficiaries++;
            }
            if(getPayout() > 0){
                withdraw();
            }
            balances[msg.sender] = balances[msg.sender].add(msg.value);
            time[msg.sender] = block.timestamp;
            allDeposits += msg.value;
            emit Deposit(msg.sender, msg.value, block.timestamp);
        } else {
            withdraw();
        }
    }
    function getPayout()
        private
        view
        returns(uint256)
    {
        uint256 percent = getPercent.mul(startRate).div(10**18);
        uint256 different = now.sub(time[msg.sender]).mul(percent).div(contractDuration);
        uint256 payout = different.add(balances[msg.sender]);

        return payout;
    }
    function withdraw()
        private
        isIssetUser
    {
        require(time[msg.sender] < now, "Too fast payment request. The time of payment has not yet come.");
        uint256 payout = getPayout();
        time[msg.sender] = now;
        msg.sender.transfer(payout);
        allPercents += payout;
        lastPayment = now;
        emit Withdraw(msg.sender, payout);
    }
}

