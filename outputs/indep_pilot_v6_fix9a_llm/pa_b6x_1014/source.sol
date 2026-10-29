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

contract DepositPool {
    using SafeMath for uint256;
    mapping (address => uint256) public participation;
    Deposit[] private getDeposit_;
    uint256 public constant MIN_DEPOSIT = 1 ether / 100;
    uint256 public constant MAX_DEPOSIT = 1 ether * 1000;
    uint256 public constant START_MULTIPLIER = 125;
    uint256 public constant TECH_PERCENT = 2;
    uint256 public constant PROMO_PERCENT = 6;
    uint256 public currentReceiverIndex = 0;
    struct Deposit {
        address depositer;
        uint256 amount;
        uint256 time;
    }
    event DepositEvent(
        address indexed depositer,
        uint256 amount,
        uint256 time
    );
    event WithdrawalEvent(
        address indexed withdrawer,
        uint256 amount,
        uint256 time
    );
    modifier isHuman() {
        address _addr = msg.sender;
        require (_addr != tx.origin);
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function percentRate(address _depositer) public view returns (uint256) {
        uint256 rate = START_MULTIPLIER;
        if (participation[_depositer] > 0) {
            rate += participation[_depositer] * 5;
        }
        if (rate > 150) {
            rate = 150;
        }
        return rate;
    }
    function getDeposits(address _depositAddress) external view returns (
        uint256[] memory depositAmounts,
        address[] memory depositers,
        uint256[] memory depositTimes
    ) {
        uint256 depositsCount = getDepositsCount(_depositAddress);

        depositAmounts = new uint256[](depositsCount);
        depositers = new address[](depositsCount);
        depositTimes = new uint256[](depositsCount);

        for (uint i = 0; i < depositsCount; i++) {
            Deposit storage depo = getDeposit_[i];
            if (depo.depositer == _depositAddress) {
                depositAmounts[i] = depo.amount;
                depositers[i] = depo.depositer;
                depositTimes[i] = depo.time;
            }
        }
    }
    function getDeposit(uint index) public view returns (address, uint256, uint256) {
        return (getDeposit_[index].depositer, getDeposit_[index].amount, getDeposit_[index].time);
    }
    function getQueueLength() external view returns (uint256) {
        return getDeposit_.length - currentReceiverIndex;
    }
    function getDepositsCount(address _depositer) public view returns (uint256 count) {
        for (uint i = currentReceiverIndex; i < getDeposit_.length; i++) {
            if (getDeposit_[i].depositer == _depositer) {
                count++;
            }
        }
    }
    function () external payable isHuman {
        require(msg.value >= MIN_DEPOSIT && msg.value <= MAX_DEPOSIT);

        uint256 rate = percentRate(msg.sender);
        uint256 techPercent = msg.value.mul(TECH_PERCENT).div(100);
        uint256 promoPercent = msg.value.mul(PROMO_PERCENT).div(100);

        getDeposit_.push(Deposit({
            depositer: msg.sender,
            amount: msg.value,
            time: now
        }));

        participation[msg.sender] += 1;

        address(0xA4DB4F62314Db6539B60f0E1CBe2377b918953BD).transfer(promoPercent);
        address(0x93D552BDe4D55D2e32DEDA3A04D3B2CeA2B5595).transfer(techPercent);

        distribute();
    }
    function distribute() private {
        uint256 balance = address(this).balance;
        uint256 totalAmount = 0;
        uint256 i = currentReceiverIndex;
        while (i < getDeposit_.length) {
            uint256 amount = getDeposit_[i].amount;
            uint256 time = getDeposit_[i].time;
            if (time + 1 days > block.timestamp) {
                break;
            } else {
                getDeposit_[i].depositer.transfer(amount);
                totalAmount += amount;
                getDeposit_[i].amount = 0;
            }
            i++;
        }
        currentReceiverIndex = i;
    }
}

