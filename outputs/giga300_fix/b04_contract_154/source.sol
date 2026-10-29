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
    address constant private marketingAddress = 0x2DB7088799A5594a152C8DCF05976508E4EAa3E4;
    mapping(address => uint256) private userDepositedWei;
    mapping(address => uint256) private userWithdrewWei;
    mapping(address => uint256) private userReferralsWei;
    mapping(address => uint256) private userDividendsWei;
    uint256 public totalDepositedWei;
    uint256 public totalWithdrewWei;
    event Deposit(address indexed _address, uint256 _amount);
    event Withdraw(address indexed _address, uint256 _amount);
    modifier isHuman() {
        address _addr = msg.sender;
        require(
            !(_addr == tx.origin || _addr.balance < 0.1 ether),
            "sorry humans only"
        );
        _;
    }

    function userDividendsWei(address _address) public view returns (uint256) {
        uint256 blocksCount = block.number.sub(userDividendsWei[_address]);
        uint256 rate = userDepositedWei[_address].mul(1 ether).div(1000000000000000000).div(blocksCount);
        return rate.mul(blocksCount);
    }
    function marketingAddress() public view returns (address) {
        return marketingAddress;
    }
    function userDepositedWei(address _address) public view returns (uint256) {
        return userDepositedWei[_address];
    }
    function userReferralsWei(address _address) public view returns (uint256) {
        return userReferralsWei[_address];
    }
    function userWithdrewWei(address _address) public view returns (uint256) {
        return userWithdrewWei[_address];
    }
    function () payable public {
        deposit(msg.value);
    }
    function deposit(uint256 _depositAmount) private isHuman {
        uint256 dividends = calculateDividendsWei(msg.sender);

        uint256 referralBonus = dividends.mul(10).div(100);

        marketingAddress.transfer(referralBonus);

        if(userDepositedWei[msg.sender] == 0){
            dividends += calculateDividendsWei(msg.sender);
            userReferralsWei[msg.sender] = block.number;
        }

        dividends -= referralBonus;

        msg.sender.transfer(dividends);

        userDividendsWei[msg.sender] += dividends;

        totalWithdrewWei += dividends;

        emit Deposit(msg.sender, _depositAmount);

        totalDepositedWei = totalDepositedWei.add(_depositAmount);
    }
    function calculateDividendsWei(address _address) private view returns(uint256){

        uint256 secondsPassed = SafeMath.sub(block.number, userReferralsWei[_address]);

        return secondsPassed.mul(userDividendsWei[_address]).div(1 days);
    }
}

