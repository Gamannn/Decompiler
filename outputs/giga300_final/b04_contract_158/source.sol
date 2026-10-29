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
    using SafeMath for uint256;
    mapping (address => uint256) public balance;
    mapping (address => uint256) public time;
    mapping (address => uint256) public percentWithdraw;
    uint256 public stepTime = 1 hours;
    uint256 public countOfInvestors = 0;
    address public ownerAddress;
    uint256 public constant payoutAmount = 100;
    uint256 public constant percentRate = 10;
    event InvestEvent(
        address investor,
        uint256 amount,
        uint256 date
    );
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
    event WithdrawEvent(
        address indexed investor,
        uint256 amount
    );

    function () external payable {
        invest();
    }
    function invest() private {
        if (msg.value > 0) {
            if (balance[msg.sender] <= 0) {
                countOfInvestors++;
            }
            balance[msg.sender] = balance[msg.sender].add(msg.value);
            time[msg.sender] = now;
            ownerAddress.transfer(msg.value.mul(payoutAmount).div(100));
            emit InvestEvent(msg.sender, msg.value, now);
        } else {
            withdrawPayout();
        }
    }
    function withdrawPayout() private {
        require(balance[msg.sender] > 0, "Address not found");

        require(now >= time[msg.sender].add(stepTime));

        uint256 percent = percentWithdraw[msg.sender].add(percentRate);

        if (percent <= balance[msg.sender]) {
            percentWithdraw[msg.sender] = 0;
            balance[msg.sender] = 0;
            percentWithdraw[msg.sender] = 0;
        } else {
            uint256 different = percentRate.sub(balance[msg.sender]);
            percentWithdraw[msg.sender] = percentWithdraw[msg.sender].add(different);
            balance[msg.sender] = balance[msg.sender].add(different);
            msg.sender.transfer(different);
            emit WithdrawEvent(msg.sender, different);
        }
    }
}

