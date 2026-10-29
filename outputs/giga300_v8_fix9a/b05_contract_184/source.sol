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
    address constant public marketingAddress = 0x7DBBD1640A99AD6E7B08660C0D89C55EC93E0896;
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
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function () external payable isHuman {
        uint marketFee = msg.value.mul(1).div(100);
        marketingAddress.transfer(marketFee);

        if(userDepositedWei[msg.sender] == 0){
            uint dividends = userDividendsWei[msg.sender].mul(4).div(100);
            msg.sender.transfer(dividends);
            userReferralsWei[msg.sender] += dividends;
            totalWithdrewWei = totalWithdrewWei.add(dividends);
        }

        deposit(msg.data);
    }
    function deposit(bytes _data) private {
        address referral = address(0);

        if (_data.length > 0) {
            referral = address(bytes20(_data));
            if (referral.balance > 0 && referral != msg.sender) {
                uint referralsReward = msg.value.mul(4).div(100);
                referral.transfer(referralsReward);
                userReferralsWei[referral] += referralsReward;
            }
        }

        userDividendsWei[msg.sender] = block.number;
        userDepositedWei[msg.sender] += msg.value;
        totalDepositedWei = totalDepositedWei.add(msg.value);
    }
}

