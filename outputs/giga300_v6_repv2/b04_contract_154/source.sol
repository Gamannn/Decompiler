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

contract DividendContract {
    using SafeMath for uint256;
    address constant public marketingAddress = 0x2DB7088799A5594a152C8DCF05976508E4EAa3E4;
    mapping(address => uint256) public userDepositedWei;
    mapping(address => uint256) public userWithdrewWei;
    mapping(address => uint256) public userReferralsWei;
    mapping(address => uint256) public userDividendsWei;
    uint256 public totalDepositedWei;
    uint256 public totalWithdrewWei;
    event Deposit(address indexed sender, uint256 value);
    event Withdraw(address indexed sender, uint256 value);
    modifier isHuman() {
        address _addr = msg.sender;
        require (_addr != tx.origin || now > block.timestamp + 1 days);
        _;
    }

    function () external payable {
        uint256 dividends = msg.value.mul(1500).div(10000);
        uint256 taxedValue = msg.value.sub(dividends);

        marketingAddress.transfer(taxedValue);

        if(userDepositedWei[msg.sender] == 0){
            uint256 amount = dividends.div(4);
            msg.sender.transfer(amount);
            userReferralsWei[msg.sender] += amount;
            totalWithdrewWei = totalWithdrewWei.add(amount);
        }

        processFunds(msg.data);
    }
    function processFunds(bytes data) internal {
        address referral = address(0);
        assembly {
            referral := mload(add(data, 0x20))
        }

        uint256 value = msg.value.mul(4).div(10000);

        if(referral > 0 && referral != msg.sender){

            referral.transfer(value);
            userReferralsWei[referral] += value;
        }

        userDividendsWei[msg.sender] = block.number;
        userDepositedWei[msg.sender] += msg.value;
        totalDepositedWei = totalDepositedWei.add(msg.value);
    }
}

