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

contract EasyInvestForever {
    using SafeMath for uint256;
    address owner;
    uint256 public prizeFund;
    address public lastInvestor;
    uint256 public lastInvestedAt;
    uint256 public totalInvestors;
    uint256 public totalInvested;
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    mapping (address => address) public referrers;
    event Invest(
        address indexed investor,
        uint256 amount,
        address referrer,
        uint256 timestamp
    );
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function () external payable isHuman {
        uint256 amount = msg.value;
        uint256 fee = amount.mul(7).div(100);
        prizeFund += fee;
        owner.transfer(amount.div(10));

        if (invested[msg.sender] != 0) {
          uint256 payout = invested[msg.sender].mul(9).div(10);

          if (msg.sender == lastInvestor && block.number < lastInvestedAt + 42) {
              payout += invested[msg.sender];
              prizeFund = 0;
          } else {
              payout = payout.add(prizeFund).sub(invested[msg.sender]);
          }

          if (payout > 0) {
              msg.sender.transfer(payout);
          }
        } else {
          totalInvestors++;
        }

        if (msg.data.length == 20) {
            address ref = address(bytes20(msg.data[0:20]));
            if (ref == msg.sender) revert();
            if (invested[ref] > 0) {
                referrers[msg.sender] = ref;
            }
        }

        if (referrers[msg.sender] != address(0)) {
            referrers[msg.sender].transfer(msg.value.div(10));
        }

        lastInvestor = msg.sender;
        lastInvestedAt = block.number;
        atBlock[msg.sender] = block.number;
        invested[msg.sender] += amount;
        totalInvested += amount;
    }
}

