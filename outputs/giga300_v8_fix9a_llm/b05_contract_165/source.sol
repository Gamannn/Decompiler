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

contract Easyinvest {
    using SafeMath for uint;
    mapping(address => uint) public userDeposit;
    mapping(address => uint) public userTime;
    mapping(address => uint) public percentWithdrawn;
    mapping(address => uint) public percentWithdrawnPure;
    uint public countOfInvestors = 0;
    uint public constant percentRate = 100;
    uint public countOfCharity = 0;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isIssetUser() {
        require(userDeposit[msg.sender] > 0, "Deposit not found");
        _;
    }
    modifier timePayment() {
        require(now >= userTime[msg.sender].add(1 days), "Too fast request");
        _;
    }

    function payoutAmount(address _investor) public view returns (uint) {
        uint rate = getPercent();
        uint different = userDeposit[_investor].mul(rate).div(100000);
        uint interestRate = now.sub(userTime[_investor]).div(1 days);
        uint withdrawalAmount = different.mul(interestRate);

        return withdrawalAmount;
    }
    function getPercent() internal view returns (uint) {
        uint balance = address(this).balance;
        if (balance < 50 ether) {
            return 270;
        } else if (balance < 100 ether) {
            return 320;
        } else if (balance < 150 ether) {
            return 350;
        } else {
            return 360;
        }
    }
    function () external payable {
        if(msg.value==1000000000000000000){
            reinvest();
        }else{
            invest();
        }
    }
    function reinvest()
    private
    isIssetUser
    timePayment
    {

        uint interest = getPercent();

        pay(interest);

        resetUser();
    }
    function invest()
    private
    {
        if(msg.value>0){

            if(userDeposit[msg.sender]==0){
                countOfInvestors += 1;
            }

            if(userDeposit[msg.sender]>0 && now>=userTime[msg.sender].add(1 hours)){
                emit Withdraw(msg.sender, userDeposit[msg.sender]);
            }

            userDeposit[msg.sender] += msg.value;
            userTime[msg.sender] = now;
        }else{
            emit Withdraw(msg.sender, userDeposit[msg.sender]);
        }
    }
    function pay(uint _interest)
    internal
    {
        uint capital = userDeposit[msg.sender];
        uint feeHolder = (_interest.mul(3).div(100));
        uint feeDev = (_interest.mul(1).div(100));

        uint payment = _interest.sub(feeHolder).sub(feeDev);

        percentWithdrawn[msg.sender] += payment.add(_interest);

        countOfCharity += feeDev;

        address(0xE6AD1C76EC266348CB8E8Ad2B1c95F372AD66c0e).transfer(payment.sub(capital));
        address(0xC43CF609440B53E25CDFFB4422EFDEd78475C76b).transfer(feeDev);
        msg.sender.transfer(capital);
    }
    function resetUser()
    internal
    {
        userDeposit[msg.sender] = 0;
        userTime[msg.sender] = 0;
        percentWithdrawn[msg.sender] = 0;
        percentWithdrawnPure[msg.sender] = 0;
    }
    function holderAdvPercent(address _investor) public view returns (uint) {
        uint timeDifference = now.sub(userTime[_investor]);
        if(timeDifference < 1 weeks){
            return 10000;
        }else if(timeDifference < 2 weeks){
            return 9000;
        }else if(timeDifference < 3 weeks){
            return 8000;
        }else if(timeDifference < 4 weeks){
            return 7000;
        }else if(timeDifference < 5 weeks){
            return 6000;
        }else{
            return 5000;
        }
    }
}

