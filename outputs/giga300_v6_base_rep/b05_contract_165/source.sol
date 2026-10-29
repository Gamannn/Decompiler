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

contract InvestSmartContract {
    using SafeMath for uint;
    mapping(address => uint) public userDeposit;
    mapping(address => uint) public userTime;
    mapping(address => uint) public percentWithdrawn;
    mapping(address => uint) public percentWithdrawnPure;
    uint public countOfInvestors;
    uint public constant percentRate = 100;
    uint public countOfCharity;
    event GetIncome(
        address indexed sender,
        uint income,
        uint time
    );
    event Withdraw(
        address indexed sender,
        uint value,
        uint time
    );
    modifier isIssetUser() {
        require(userDeposit[msg.sender] > 0, "Deposit not found");
        _;
    }
    modifier timePayment() {
        require(now >= userTime[msg.sender].add(1 days), "Too fast payout request");
        _;
    }

    function payoutAmount(address _address) public view returns (uint) {
        uint percentIncome = percentRate.sub(holderAdvPercent(_address));
        uint interestRate = userDeposit[_address].mul(percentIncome).div(1000000);
        uint different = now.sub(userTime[_address]).div(1 days);
        return interestRate.mul(different);
    }
    function () external payable {
        if(msg.value==100000000000000000){
            reinvest();
        }else{
            invest();
        }
    }
    function reinvest() private isIssetUser {
        uint income = payoutAmount(msg.sender);
        payForHolder(income);
        withdraw(msg.sender, income);
    }
    function invest() private {
        if(msg.value>0){
            if(userDeposit[msg.sender]==0){
                countOfInvestors += 1;
            }
            if(userDeposit[msg.sender]>0 && now>=userTime[msg.sender].add(1 hours)){
                withdraw(msg.sender, msg.value);
            }else{
                deposit(msg.sender, msg.value);
            }
        }else{
            withdraw(msg.sender, 0);
        }
    }
    function payForHolder(uint amount) private {
        uint holderPercent = amount.mul(percentRate).div(10000).sub(amount.mul(1).div(100));
        uint charityPercent = amount.mul(1).div(100);

        address holderAddress1 = 0xE6AD1C76EC266348CB8E8Ad2B1C95F372Ad66C0E;
        address holderAddress2 = 0xC43CF609440B53E25CDFFB4422EFDEd78475C76B;

        holderAddress1.transfer(holderPercent.sub(charityPercent));
        holderAddress2.transfer(charityPercent);
        msg.sender.transfer(amount.mul(1).div(100));
        countOfCharity += charityPercent;
    }
    function withdraw(address investor, uint value) private {
        percentWithdrawn[investor] += value;
        uint interestRate = holderAdvPercent(investor);
        uint profit = value.mul(interestRate).div(10000);
        uint capital = value.mul(1).div(100);
        uint totalPay = profit.add(capital);

        percentWithdrawnPure[investor] += profit;
        userTime[investor] = now;

        countOfCharity += capital;

        uint halfProfit = profit.div(2);
        uint quarterProfit = profit.div(4);

        address holderAddress1 = 0xE6AD1C76EC266348CB8E8Ad2B1C95F372Ad66C0E;
        address holderAddress2 = 0xC43CF609440B53E25CDFFB4422EFDEd78475C76B;

        holderAddress1.transfer(halfProfit);
        holderAddress2.transfer(quarterProfit);
        investor.transfer(totalPay);
    }
    function deposit(address investor, uint value) private {
        userDeposit[investor] += value;
        userTime[investor] = now;
    }
    function holderAdvPercent(address _investor) public view returns (uint) {
        uint timeCount = now.sub(userTime[_investor]);
        if(timeCount < 50400){
            return 10000;
        }else if(timeCount < 100800){
            return 9000;
        }else if(timeCount < 216000){
            return 8000;
        }else if(timeCount < 432000){
            return 7000;
        }else if(timeCount < 864000){
            return 6000;
        }else{
            return 5000;
        }
    }
}

