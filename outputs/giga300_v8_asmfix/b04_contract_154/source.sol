pragma solidity ^0.4.25;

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

contract EtherDividendSystem {
    using SafeMath for uint;
    address constant public marketingAddress = 0x2DB7088799A5594a152C8DCF05976508E4EAa3e4;
    mapping(address => uint) public userDepositedWei;
    mapping(address => uint) public userWithdrewWei;
    mapping(address => uint) public userReferralsWei;
    mapping(address => uint) public userDividendsWei;
    uint public totalDepositedWei;
    uint public totalWithdrewWei;
    event Deposit(
        address indexed user,
        uint amount,
        uint time
    );
    event Withdraw(
        address indexed user,
        uint amount,
        uint time
    );
    event Referral(
        address indexed referrer,
        address indexed referral,
        uint amount,
        uint time
    );
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function () external payable isHuman {
        uint dividends = msg.value.mul(15).div(100);
        uint marketings = dividends.div(100);
        marketingAddress.transfer(marketings);

        if(userDepositedWei[msg.sender] == 0){
            uint amount = msg.value.mul(4).div(100);
            address referrer = address(bytes20(msg.data[36:68]));
            if(referrer > 0 && referrer != msg.sender){
                referrer.transfer(amount);
                userReferralsWei[referrer] += amount;
            }
            userDividendsWei[msg.sender] = block.number;
        }

        uint depositAmount = msg.value.mul(4).div(100);
        userDepositedWei[msg.sender] += depositAmount;
        totalDepositedWei = totalDepositedWei.add(depositAmount);
    }
}

