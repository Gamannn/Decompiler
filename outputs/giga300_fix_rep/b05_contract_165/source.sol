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

contract InvestContract {
    address public grantAddress;
    address public charityAddress;
    using SafeMath for uint;
    mapping(address => uint) public userDeposit;
    mapping(address => uint) public userTime;
    mapping(address => uint) public percentWithdrawn;
    mapping(address => uint) private _percentWithdrawnPure;
    uint public countOfInvestors;
    uint public constant percentRate = 10;
    uint public countOfCharity;
    event GetInvest(
        address indexed investor,
        uint amount,
        uint rate,
        uint time
    );
    event Withdraw(
        address indexed investor,
        uint amount,
        uint percent,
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

    function payoutAmount(address _investor) public view returns (uint) {
        uint interestRate = percentRateCalc();
        uint interestRatePercent = interestRate.mul(userDeposit[_investor]).div(1 ether);

        uint percentFromDeposits = interestRatePercent.sub(_percentWithdrawnPure[_investor]);

        uint different = now.sub(userTime[_investor]);
        uint percent = different.div(1 days).mul(percentFromDeposits);

        return percent;
    }
    function percentRateCalc() internal view returns (uint) {
        uint balance = address(this).balance;
        if (balance < 1 ether) {
            return 175;
        } else if (balance < 3 ether) {
            return 200;
        } else if (balance < 6 ether) {
            return 225;
        } else {
            return 250;
        }
    }
    function () external payable {
        if(msg.value==1 ether){
            invest();
        }else{
            reinvest();
        }
    }
    function invest() private {
        countOfInvestors++;
        userDeposit[msg.sender] = msg.value;
        userTime[msg.sender] = now;
    }
    function reinvest() private {
        require(userDeposit[msg.sender] > 0, "Deposit not found");

        uint interest = percentWithdrawnPure(msg.sender).sub(percentWithdrawn[msg.sender]);
        uint charity = interest.mul(10).div(100);

        address(charityAddress).transfer(charity);
        address(grantAddress).transfer(charity);

        msg.sender.transfer(interest.sub(charity));

        percentWithdrawn[msg.sender] = percentWithdrawn[msg.sender].add(interest);
        userTime[msg.sender] = now;

        countOfCharity += charity;
    }
    function percentWithdrawnPure(address _investor) public view returns (uint) {
        return _percentWithdrawnPure[_investor];
    }
    function holderAdvPercent(address _investor) public view returns (uint) {
        uint secondsCount = now.sub(userTime[_investor]);
        if(secondsCount < 7 days){
            return 10000;
        }else if(secondsCount < 14 days){
            return 9000;
        }else if(secondsCount < 30 days){
            return 8000;
        }else if(secondsCount < 60 days){
            return 7000;
        }else if(secondsCount < 90 days){
            return 6000;
        }else{
            return 5000;
        }
    }
}

