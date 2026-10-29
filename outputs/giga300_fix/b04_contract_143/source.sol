pragma solidity ^0.4.18;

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

contract BetMaster {
    address owner;
    uint256 constant private MIN_BET = 0.001 ether;
    uint256 constant private MAX_BET = 0.1 ether;
    uint256 constant private HOUSE_FEE = 10;
    uint256 constant private HOUSE_FEE_DENOMINATOR = 100;
    uint256 constant private BET_EXPIRY_TIME = 1 hours;
    mapping(address => bool) private players;
    mapping(bytes32 => bool) private bets;
    event BetPlaced(
        address indexed player,
        uint256 amount,
        uint256 expiryTime,
        bytes32 betId
    );
    event BetCollected(
        address indexed player,
        uint256 amount,
        bytes32 betId
    );
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function()
    public
    payable
    {
        revert();
    }
    function kill() external onlyOwner {
        selfdestruct(owner);
    }
    function checkContractBalance()
    public
    constant
    returns (uint256 balance)
    {
        return this.balance;
    }
    function bet(uint256 value, uint256 betType) external payable {
        require(tx.origin == msg.sender);

        require(value > 0 && value <= MAX_BET);
        require(betType > 0 && betType <= 10);

        require(msg.value >= MIN_BET);

        uint256 houseFee = SafeMath.div(SafeMath.mul(msg.value, HOUSE_FEE), HOUSE_FEE_DENOMINATOR);
        uint256 totalBet = value + houseFee;
        uint256 remainder = SafeMath.sub(msg.value, totalBet);

        uint256 firstNumber = getFirstRandomNumber();
        uint256 secondNumber = getSecondRandomNumber();

        bytes32 betId = keccak256(this, value, betType, firstNumber, secondNumber);

        if (value == betType) {
            if ((firstNumber == 1 || firstNumber == 6) && (secondNumber == 1 || secondNumber == 6)) {
                uint256 winnings = msg.value * 3;
                emit BetPlaced(msg.sender, value, block.timestamp + BET_EXPIRY_TIME, betId);
                msg.sender.transfer(winnings);
            } else if (firstNumber == secondNumber) {
                uint256 winnings = msg.value * 2;
                emit BetPlaced(msg.sender, value, block.timestamp + BET_EXPIRY_TIME, betId);
                msg.sender.transfer(winnings);
            } else {
                emit BetPlaced(msg.sender, value, block.timestamp + BET_EXPIRY_TIME, betId);
            }
        } else {
            emit BetPlaced(msg.sender, value, block.timestamp + BET_EXPIRY_TIME, betId);
        }
    }
    function getFirstRandomNumber() private view returns (uint256) {
        return uint256(blockhash(block.number - 1)) % 6 + 1;
    }
    function getSecondRandomNumber() private view returns (uint256) {
        return uint256(blockhash(block.number - 2)) % 6 + 1;
    }
    function collect(uint256 amount) public onlyOwner {
        require(amount < this.balance);

        owner.transfer(amount);
    }
}

