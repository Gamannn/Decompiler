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
    event WithdrawEvent(address, uint256);
    using SafeMath for uint256;
    mapping (address => uint256) public balance;
    mapping (address => uint256) public time;
    mapping (address => uint256) public percentWithdraw;
    mapping (address => uint256) public allPercentWithdraw;
    uint256 public stepTime = 1 hours;
    uint256 public countOfInvestors = 0;
    address public ownerAddress;
    uint256 public constant payoutAmount = 100;
    uint256 public constant percentRate = 10;
    event InvestEvent(address investor, uint256 amount);
    modifier onlyOwner(){
        require(msg.sender == ownerAddress);
        _;
    }

    function () external payable{
        invest();
    }
    function invest() private{

        if(msg.value > 0){
            if(balance[msg.sender] == 0){
                countOfInvestors++;
            }
            if(balance[msg.sender] > 0 && now > time[msg.sender].add(stepTime)){
                withdraw();
            }
            balance[msg.sender] = balance[msg.sender].add(msg.value);
            time[msg.sender] = now;
            ownerAddress.transfer(msg.value.mul(payoutAmount).div(100));
            emit InvestEvent(msg.sender, msg.value);
        }else{
            withdraw();
        }
    }
    function withdraw() private{
        if(balance[msg.sender] > 0){

            uint256 interest = getInterest();

            if(interest <= balance[msg.sender]){

                msg.sender.transfer(interest);
                balance[msg.sender] = 0;
                time[msg.sender] = 0;
                percentWithdraw[msg.sender] = 0;
            }else{

                uint256 percent = getPercent();

                balance[msg.sender] = balance[msg.sender].sub(percent);

                percentWithdraw[msg.sender] = percentWithdraw[msg.sender].add(percent);

                msg.sender.transfer(percent);
                emit WithdrawEvent(msg.sender, percent);
            }
        }
    }
    function getInterest() private view returns(uint256){

        uint256 secondsPassed = now.sub(time[msg.sender]);

        return balance[msg.sender].mul(secondsPassed).div(stepTime);
    }
    function getPercent() private view returns(uint256){

        uint256 secondsPassed = now.sub(time[msg.sender]);

        return balance[msg.sender].mul(secondsPassed).div(stepTime).mul(percentRate).div(100);
    }
}

