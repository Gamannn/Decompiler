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

contract Invest {
    using SafeMath for uint256;
    mapping (address => uint256) public balance;
    mapping (address => uint256) public time;
    mapping (address => uint256) public percentWithdraw;
    mapping (address => uint256) public allPercentWithdraw;
    uint256 public stepTime = 1 hours;
    uint256 public countOfInvestors = 0;
    address public ownerAddress;
    uint256 public constant percentRate = 1;
    uint256 public constant payoutAmount = 100;
    event InvestEvent(address investor, uint256 amount);
    modifier isIssetUser() {
        require(balance[msg.sender] > 0, "Not found your invest");
        _;
    }
    modifier isExistUser() {
        require(balance[msg.sender] <= 0, "Your invest already exist");
        _;
    }
    modifier isOwner() {
        require(msg.sender == ownerAddress, "Only owner can do this action");
        _;
    }

    function () public payable {
        invest();
    }
    function invest() private {
        if (msg.value > 0) {
            if (balance[msg.sender] == 0) {
                countOfInvestors++;
            }
            if (balance[msg.sender] > 0 && time[msg.sender] > now) {
                reinvest();
            } else {
                resetValues();
            }
            balance[msg.sender] = balance[msg.sender].add(msg.value);
            time[msg.sender] = now;
            ownerAddress.transfer(msg.value.mul(percentRate).div(100));
            emit InvestEvent(msg.sender, msg.value);
        } else {
            withdraw();
        }
    }
    function reinvest() private {
        uint256 interest = getInterest();
        balance[msg.sender] = balance[msg.sender].add(interest);
        percentWithdraw[msg.sender] = 0;
        time[msg.sender] = now;
    }
    function resetValues() private {
        uint256 interest = getInterest();
        ownerAddress.transfer(interest);
        percentWithdraw[msg.sender] = 0;
    }
    function withdraw() private {
        uint256 interest = getInterest();
        msg.sender.transfer(interest);
    }
    function getInterest() private view returns(uint256) {
        uint256 secondsPassed = now.sub(time[msg.sender]);
        return balance[msg.sender].mul(secondsPassed).div(stepTime);
    }
}

