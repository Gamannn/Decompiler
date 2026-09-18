pragma solidity ^0.4.18;

contract Crowdsale {
    using SafeMath for uint;
    mapping (uint => mapping(address => uint)) public balance;
    mapping (uint => mapping(address => uint)) public time;
    mapping (uint => mapping(address => uint)) public percentWithdraw;
    mapping (uint => mapping(address => uint)) public allPercentWithdraw;
    mapping (uint => address) public investorsByRound;
    uint public percentRate = 100;
    uint public payoutAmount = 100000000000000000;
    uint public totalRaised = 0;
    uint public totalWithdrawed = 0;
    uint public projectPercent = 100;
    uint public rounds_counter = 0;
    uint public countOfInvestors = 0;
    uint public stepTime = 1 days;
    bool public started = false;
    address public ownerAddress;
    event Invest(address investor, uint amount);
    event Withdraw(address investor, uint amount);
    modifier onlyOwner() {
        require(msg.sender == ownerAddress);
        _;
    }
    modifier onlyStarted() {
        require(started);
        _;
    }
    modifier onlyNotStarted() {
        require(!started);
        _;
    }

    function start() external onlyOwner {
        started = true;
    }
}

// dropped 1 malformed fragment(s) from the model output
