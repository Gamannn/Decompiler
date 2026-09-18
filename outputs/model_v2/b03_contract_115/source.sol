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

contract ICO {
    using SafeMath for uint256;
    mapping (uint256 => mapping (address => uint256)) private _balances;
    mapping (uint256 => mapping (address => uint256)) private _time;
    mapping (uint256 => mapping (address => uint256)) private _percentWithdraw;
    mapping (uint256 => mapping (address => uint256)) private _allPercentWithdraw;
    mapping (uint256 => address) private _investorsByRound;
    uint256 public countOfInvestors;
    uint256 public stepTime;
    uint256 public totalRaised;
    uint256 public totalWithdrawed;
    uint256 public rounds_counter;
    uint256 public projectPercent;
    bool public started;
    address public ownerAddress;
    event Invest(address indexed investor, uint256 round, uint256 amount);
    event Withdraw(address indexed investor, uint256 round, uint256 amount);
    event Start();
    modifier onlyOwner() {
      require(msg.sender == ownerAddress);
      _;
    }

    function balance(uint256 _round, address _investor) public view returns (uint256) {
        return _balances[_round][_investor];
    }
    function percentWithdraw(uint256 _round, address _investor) public view returns (uint256) {
        return _percentWithdraw[_round][_investor];
    }
    function time(uint256 _round, address _investor) public view returns (uint256) {
        return _time[_round][_investor];
    }
    function payoutAmount() public view returns (uint256) {
        uint256 currentBalance = address(this).balance;
        uint256 invested = _balances[rounds_counter][msg.sender];
        uint256 percent = percentRate();
        uint256 percentWithdraw = _percentWithdraw[rounds_counter][msg.sender];
        uint256 result = invested.mul(percent).div(100).sub(percentWithdraw);

        return result;
    }
    function investorsByRound(uint256 _round) public view returns (address) {
        return _investorsByRound[_round];
    }
    function percentRate() public view returns (uint256) {
        uint256 rate = projectPercent;
        uint256 balance = address(this).balance;
        if (balance < 0.2 ether) {
            return 14;
        } else if (rate < 1500000000000000000) {
            return 14 + 5;
        } else if (rate < 2000000000000000000) {
            return 14 + 10;
        } else if (rate < 2500000000000000000) {
            return 14 + 15;
        } else {
            return 14 + 20;
        }
    }
    function start() external onlyOwner {
        started = true;
    }
    function allPercentWithdraw(uint256 _round, address _investor) public view returns (uint256) {
        return _allPercentWithdraw[_round][_investor];
    }
}

// dropped 1 malformed fragment(s) from the model output
