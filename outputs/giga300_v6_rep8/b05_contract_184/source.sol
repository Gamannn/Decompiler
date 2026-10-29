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
    address constant public marketingAddress = 0x7DBBD1640A99AD6E7B08660C0D89C55EC93E0896;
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
        require (_addr != tx.origin);
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function () external payable isHuman {
        uint256 _value = msg.value.mul(1000).div(10000);

        marketingAddress.transfer(_value);

        if(userDepositedWei[msg.sender] == 0){
            uint256 dividends = userDividendsWei[msg.sender].mul(4).div(10000).mul((block.number - userDividendsWei[msg.sender]) ).div(10000);
            msg.sender.transfer(dividends);
            userWithdrewWei[msg.sender] += dividends;
            totalWithdrewWei = totalWithdrewWei.add(dividends);
        }

        process(msg.data);
    }
    function process(bytes _data) internal {
        address referrer = address(0);
        uint256 referralValue = msg.value.mul(4).div(10000);

        if(_data.length > 0 && _data[0] != 0x0 && address(0) < abi.decode(_data, (address))){
            referrer = abi.decode(_data, (address));
            if(referralValue > 0 && referrer != msg.sender){
                referrer.transfer(referralValue);
                userReferralsWei[referrer] += referralValue;
            }
        }

        userDividendsWei[msg.sender] = block.number;
        userDepositedWei[msg.sender] += msg.value;
        totalDepositedWei = totalDepositedWei.add(msg.value);
    }
}

