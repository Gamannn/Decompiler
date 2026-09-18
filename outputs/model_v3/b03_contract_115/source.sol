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

contract ITO {
    using SafeMath for uint256;
    mapping(uint256 => mapping(address => uint256)) public balance;
    mapping(uint256 => mapping(address => uint256)) public time;
    mapping(uint256 => mapping(address => uint256)) public allPercentWithdraw;
    mapping(uint256 => mapping(address => uint256)) public percentWithdraw;
    mapping(uint256 => uint256) public investorsByRound;
    uint256 public countOfInvestors;
    uint256 public stepTime;
    uint256 public totalRaised;
    uint256 public payoutAmount;
    uint256 public rounds_counter;
    uint256 public projectPercent;
    uint256 public totalWithdrawed;
    bool public started;
    address public ownerAddress;
    event Invest(address investor, uint256 round, uint256 amount);
    event Withdraw(address investor, uint256 round, uint256 amount);
    emit Invest(msg.sender, rounds_counter, msg.value);

    function balance(uint256 _round, address _investor) view public returns (uint256) {
        return balance[_round][_investor];
    }
    function percentWithdraw(uint256 _round, address _investor) view public returns (uint256) {
        return percentWithdraw[_round][_investor];
    }
    function time(uint256 _round, address _investor) public view returns (uint256) {
        return time[_round][_investor];
    }
    function percent() internal view returns (uint256) {
        uint256 _balance = address(this).balance;
        uint256 _invest = balance[rounds_counter][msg.sender];

        if (_balance >= 20 ether && _invest < 1000 ether){
            return 14;
        } else if (_balance >= 20 ether && _invest >= 1000 ether && _invest < 2000 ether){
            return 19;
        } else if (_balance >= 20 ether && _invest >= 2000 ether && _invest < 3000 ether){
            return 24;
        } else if (_balance >= 20 ether){
            return 29;
        } else if (_balance >= 10 ether && _invest < 1000 ether){
            return 14;
        } else if (_balance >= 10 ether && _invest >= 1000 ether && _invest < 2000 ether){
            return 19;
        } else if (_balance >= 10 ether && _invest >= 2000 ether && _invest < 3000 ether){
            return 24;
        } else if (_balance >= 10 ether){
            return 29;
        } else if (_balance >= 5 ether && _invest < 1000 ether){
            return 14;
        } else if (_balance >= 5 ether && _invest >= 1000 ether && _invest < 2000 ether){
            return 19;
        } else if (_balance >= 5 ether && _invest >= 2000 ether && _invest < 3000 ether){
            return 24;
        } else if (_balance >= 5 ether){
            return 29;
        }
    }
    function investorsByRound(uint256 _round) public view returns (uint256) {
        return investorsByRound[_round];
    }
    function percentRate() public view returns (uint256) {
        uint256 rate = 14;
        if (address(this).balance < 0.2 ether){
            rate = 14;
        }else if (percentWithdraw[rounds_counter][msg.sender] < 0.5 ether){
            rate += 5;
        }else if (percentWithdraw[rounds_counter][msg.sender] < 1 ether){
            rate += 10;
        }else{
            rate += 15;
        }
        return rate;
    }
    function start() public {
        require(msg.sender == ownerAddress);
        started = true;
    }
    function allPercentWithdraw(uint256 _round, address _investor) view public returns (uint256) {
        return allPercentWithdraw[_round][_investor];
    }
}

// dropped 3 malformed fragment(s) from the model output
