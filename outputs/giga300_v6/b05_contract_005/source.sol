pragma solidity ^0.4.11;

contract EtherJackPot {
    address developer;
    mapping (address => uint) public earnings;
    mapping (address => uint) public dividendShares;
    uint public totalDividendShares;
    uint public constant DEVELOPER_FEE_FRAC_TOP = 5;
    uint public constant DEVELOPER_FEE_FRAC_BOT = 100;
    uint public constant DIVIDEND_FUND_FRAC_TOP = 20;
    uint public constant DIVIDEND_FUND_FRAC_BOT = 100;
    uint public constant NEXT_POT_FRAC_TOP = 1;
    uint public constant NEXT_POT_FRAC_BOT = 2;
    uint public constant BASE_DURATION = 57600;
    uint public constant MINIMUM_DURATION = 18000;
    uint public constant DURATION_DECREASE_PER_ETHER = 180;
    uint public constant MIN_LEADER_FRAC_TOP = 5;
    uint public constant MIN_LEADER_FRAC_BOT = 1000;
    uint public dividendFund;
    uint public round;
    uint public pot;
    address public leader;
    uint public deadline;
    event Bid(address indexed sender, uint amount);
    event Withdrawal(address indexed recipient, uint amount);
    modifier onlyDeveloper() {
        if (msg.sender != developer) throw;
        _;
    }

    function bid() payable {

        uint fee = msg.value * DEVELOPER_FEE_FRAC_TOP / DEVELOPER_FEE_FRAC_BOT;
        uint dividendShare = msg.value * DIVIDEND_FUND_FRAC_TOP / DIVIDEND_FUND_FRAC_BOT;
        uint nextPot = msg.value * NEXT_POT_FRAC_TOP / NEXT_POT_FRAC_BOT;
        uint payout = msg.value - fee - dividendShare - nextPot;

        if (round == 0 || now >= deadline) {
            round += 1;
            pot = nextPot;
            leader = msg.sender;
            deadline = now + BASE_DURATION - DURATION_DECREASE_PER_ETHER * msg.value / 1 ether;
        } else {
            if (msg.sender == leader && msg.value > pot * MIN_LEADER_FRAC_TOP / MIN_LEADER_FRAC_BOT) {
                deadline = now + BASE_DURATION - DURATION_DECREASE_PER_ETHER * msg.value / 1 ether;
            }

            pot += nextPot;
        }

        dividendFund += dividendShare;

        earnings[msg.sender] += payout + fee;

        Bid(msg.sender, msg.value);
    }
    function withdrawDividends() {

        if (dividendShares[msg.sender] <= 0) throw;

        var share = dividendShares[msg.sender];
        assert(share <= totalDividendShares);

        var payout = safeDiv(safeMul(share, dividendFund), totalDividendShares);
        assert(payout <= this.balance);

        dividendShares[msg.sender] = 0;
        totalDividendShares = safeSub(totalDividendShares, share);
        dividendFund = safeSub(dividendFund, payout);

        msg.sender.transfer(payout);
        Withdrawal(msg.sender, block.timestamp, share, payout, totalDividendShares, dividendFund);
    }
    function safeDiv(uint x, uint y) internal returns (uint z) {
        if (y == 0) return 0;
        z = x / y;
        assert(x == y * z + x % y);
    }
    function safeMul(uint x, uint y) internal returns (uint z) {
        if (x == 0) return 0;
        z = x * y;
        assert(z / x == y);
    }
    function safeSub(uint x, uint y) internal returns (uint z) {
        if (x <= y) throw;
        return x - y;
    }
    function withdrawEarnings() {

        if (now > deadline) {
            uint newDeadline = safeSub(now, safeDiv(pot, NEXT_POT_FRAC_TOP * NEXT_POT_FRAC_BOT));

            Bid(leader, pot);

            earnings[leader] += safeAdd(earnings[leader], safeMul(newDeadline - deadline, pot / NEXT_POT_FRAC_TOP));
            round++;
            pot = safeDiv(pot, NEXT_POT_FRAC_TOP);
            leader = developer;
            deadline = now + safeDiv(safeSub(deadline, now), 2);
            Bid(leader, pot);
        }

        if (earnings[msg.sender] <= 0) throw;

        if (earnings[msg.sender] > this.balance) throw;

        var amount = earnings[msg.sender];
        earnings[msg.sender] = 0;
        msg.sender.transfer(amount);

        Withdrawal(msg.sender, amount);
    }
    function safeAdd(uint x, uint y) internal returns (uint z) {
        assert((z = x + y) >= x);
    }
    function assert(bool assertion) internal {
        if (!assertion) throw;
    }
}

