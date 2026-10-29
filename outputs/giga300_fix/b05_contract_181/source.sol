pragma solidity ^0.4.24;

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

contract InvestContract {
    using SafeMath for uint256;
    address owner;
    uint256 public prizeFund;
    address public lastInvestor;
    uint256 public lastInvestedAt;
    uint256 public totalInvested;
    uint256 public totalInvestors;
    mapping(address => uint256) public invested;
    mapping(uint256 => uint256) public atBlock;
    mapping(address => address) public referrers;
    event Invest(address investor, uint256 amount, uint256 timestamp);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function () external payable {
        require(msg.value == 0.001 ether || msg.value == 0.01 ether || msg.value == 0.1 ether || msg.value == 1 ether);

        prizeFund += msg.value * 7 / 100;

        owner.transfer(msg.value / 10);

        if (invested[msg.sender] > 0) {
            uint256 percent = ((address(this).balance - prizeFund) * 9 / 10) / invested[msg.sender];
            uint256 diff = percent * (block.number - atBlock[msg.sender]) / 6048000;

            if (diff > percent) {
                diff = percent;
            }

            uint256 value = diff;

            if (lastInvestor == msg.sender && block.number < lastInvestedAt + 30 days) {
                value = diff + invested[msg.sender];
                prizeFund += value;
                atBlock[msg.sender] = 0;
            } else {
                referrers[msg.sender] = lastInvestor;
                invested[lastInvestor] += value / 10;
            }

            msg.sender.transfer(value);
        } else {
            totalInvestors += 1;
        }

        lastInvestor = msg.sender;
        lastInvestedAt = block.number;
        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
        totalInvested += msg.value;

        emit Invest(msg.sender, msg.value, now);
    }
}

