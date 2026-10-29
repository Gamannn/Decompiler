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
    address constant private marketingAddress = 0x7DBBD1640A99Ad6E7B08660C0D89C55EC93E0896;
    mapping(address => uint256) public userDepositedWei;
    mapping(address => uint256) public userWithdrewWei;
    mapping(address => uint256) public userReferralsWei;
    mapping(address => uint256) public userDividendsWei;
    uint256 public totalDepositedWei;
    uint256 public totalWithdrewWei;
    event Deposit(address indexed addr, uint256 amount);
    event Withdraw(address indexed addr, uint256 amount);
    event Referral(address indexed referrer, address indexed referral, uint256 amount);
    modifier isHuman() {
        address _addr = msg.sender;
        require(_addr != tx.origin, "sorry humans only");
        _;
    }

    function marketingAddress() public view returns (address) {
        return marketingAddress;
    }
    function () payable public {
        deposit(msg.value);
    }
    function deposit(uint256 _amount) private isHuman {
        uint256 dividends = calculateDividendsWei(msg.sender, _amount);

        if (msg.value > 0 && userReferralsWei[msg.sender] > 0) {
            address referrer = address(uint256(userReferralsWei[msg.sender]));
            uint256 referralBonus = dividends.mul(1).div(100);
            referrer.transfer(referralBonus);
            userReferralsWei[referrer] += referralBonus;
        }

        if (userDepositedWei[msg.sender] == 0) {
            uint256 firstReferralBonus = dividends.mul(1).div(100);
            marketingAddress.transfer(firstReferralBonus);
            userReferralsWei[marketingAddress] += firstReferralBonus;
        }

        userDividendsWei[msg.sender] += dividends;
        totalDepositedWei = totalDepositedWei.add(_amount);
        userDepositedWei[msg.sender] += msg.value;
    }
    function calculateDividendsWei(address _addr, uint256 _amount) private view returns (uint256) {
        uint256 percent = 100;
        uint256 dividends = (_amount.mul(percent)) / 10000;
        return dividends;
    }
}

