pragma solidity ^0.4.24;

contract Shuriken {
    uint public constant NETWORK_FEE = 0;
    uint public constant ODDS_1 = 1000000000000000000;
    uint public constant DISPUTE_THRESHOLD = 1000000000000000000;
    uint public constant EXPIRATION = 1 hours;
    Market[] private markets;
    address public root;
    uint public total;
    mapping(bytes32 => Report) private reports;
    struct Market {
        uint index;
        uint amount;
        bytes32 question;
        uint odds_1;
        uint odds_2;
        bytes32 answer;
        bool resolved;
        bool refunded;
        bool disputed;
        bool collected;
        bool test_drive;
        address reporter;
        address challenger;
        address winner;
        address loser;
        uint trial;
        uint trial_amount;
        uint trial_expiration;
        uint trial_refund;
        uint trial_dispute_threshold;
        uint trial_network_fee;
        uint trial_odds_1;
        uint trial_odds_2;
        bytes32 trial_answer;
        bool trial_resolved;
        bool trial_refunded;
        bool trial_disputed;
        bool trial_collected;
    }
    struct Report {
        uint index;
        uint amount;
        bytes32 question;
        uint odds_1;
        uint odds_2;
        bytes32 answer;
        bool resolved;
        bool refunded;
        bool disputed;
        bool collected;
        bool test_drive;
        address reporter;
        address challenger;
        address winner;
        address loser;
        uint trial;
        uint trial_amount;
        uint trial_expiration;
        uint trial_refund;
        uint trial_dispute_threshold;
        uint trial_network_fee;
        uint trial_odds_1;
        uint trial_odds_2;
        bytes32 trial_answer;
        bool trial_resolved;
        bool trial_refunded;
        bool trial_disputed;
        bool trial_collected;
    }
    event CreateMarket(
        uint indexed index,
        uint amount,
        bytes32 question,
        uint odds_1,
        uint odds_2,
        bytes32 answer,
        bool resolved,
        bool refunded,
        bool disputed,
        bool collected,
        bool test_drive,
        address reporter,
        address challenger,
        address winner,
        address loser,
        uint trial,
        uint trial_amount,
        uint trial_expiration,
        uint trial_refund,
        uint trial_dispute_threshold,
        uint trial_network_fee,
        uint trial_odds_1,
        uint trial_odds_2,
        bytes32 trial_answer,
        bool trial_resolved,
        bool trial_refunded,
        bool trial_disputed,
        bool trial_collected
    );
    event Dispute(
        uint indexed index,
        uint amount,
        bytes32 question,
        uint odds_1,
        uint odds_2,
        bytes32 answer,
        bool resolved,
        bool refunded,
        bool disputed,
        bool collected,
        bool test_drive,
        address reporter,
        address challenger,
        address winner,
        address loser,
        uint trial,
        uint trial_amount,
        uint trial_expiration,
        uint trial_refund,
        uint trial_dispute_threshold,
        uint trial_network_fee,
        uint trial_odds_1,
        uint trial_odds_2,
        bytes32 trial_answer,
        bool trial_resolved,
        bool trial_refunded,
        bool trial_disputed,
        bool trial_collected
    );
    event Resolve(
        uint indexed index,
        uint amount,
        bytes32 question,
        uint odds_1,
        uint odds_2,
        bytes32 answer,
        bool resolved,
        bool refunded,
        bool disputed,
        bool collected,
        bool test_drive,
        address reporter,
        address challenger,
        address winner,
        address loser,
        uint trial,
        uint trial_amount,
        uint trial_expiration,
        uint trial_refund,
        uint trial_dispute_threshold,
        uint trial_network_fee,
        uint trial_odds_1,
        uint trial_odds_2,
        bytes32 trial_answer,
        bool trial_resolved,
        bool trial_refunded,
        bool trial_disputed,
        bool trial_collected
    );
    event Collect(
        uint indexed index,
        uint amount,
        bytes32 question,
        uint odds_1,
        uint odds_2,
        bytes32 answer,
        bool resolved,
        bool refunded,
        bool disputed,
        bool collected,
        bool test_drive,
        address reporter,
        address challenger,
        address winner,
        address loser,
        uint trial,
        uint trial_amount,
        uint trial_expiration,
        uint trial_refund,
        uint trial_dispute_threshold,
        uint trial_network_fee,
        uint trial_odds_1,
        uint trial_odds_2,
        bytes32 trial_answer,
        bool trial_resolved,
        bool trial_refunded,
        bool trial_disputed,
        bool trial_collected
    );
    event Refund(
        uint indexed index,
        uint amount,
        bytes32 question,
        uint odds_1,
        uint odds_2,
        bytes32 answer,
        bool resolved,
        bool refunded,
        bool disputed,
        bool collected,
        bool test_drive,
        address reporter,
        address challenger,
        address winner,
        address loser,
        uint trial,
        uint trial_amount,
        uint trial_expiration,
        uint trial_refund,
        uint trial_dispute_threshold,
        uint trial_network_fee,
        uint trial_odds_1,
        uint trial_odds_2,
        bytes32 trial_answer,
        bool trial_resolved,
        bool trial_refunded,
        bool trial_disputed,
        bool trial_collected
    );
    modifier onlyRoot() {
        require(msg.sender == root);
        _;
    }
    event Withdrawal(uint value);

    function _createMarket(
        address challenger,
        uint amount,
        bytes32 question,
        uint odds_1,
        uint odds_2,
        uint expiration,
        bytes32 answer
    ) external payable {

        Market memory market = Market({
            index: 0,
            amount: 0,
            question: 0,
            odds_1: 0,
            odds_2: 0,
            answer: 0,
            resolved: false,
            refunded: false,
            disputed: false,
            collected: false,
            test_drive: false,
            reporter: msg.sender,
            challenger: challenger,
            winner: 0,
            loser: 0,
            trial: 0,
            trial_amount: 0,
            trial_expiration: 0,
            trial_refund: 0,
            trial_dispute_threshold: 0,
            trial_network_fee: 0,
            trial_odds_1: 0,
            trial_odds_2: 0,
            trial_answer: 0,
            trial_resolved: false,
            trial_refunded: false,
            trial_disputed: false,
            trial_collected: false
        });

        uint index = markets.length++;
        market.index = index;
        markets[index] = market;

        emit CreateMarket(
            index,
            amount,
            question,
            odds_1,
            odds_2,
            answer,
            market.resolved,
            market.refunded,
            market.disputed,
            market.collected,
            market.test_drive,
            market.reporter,
            market.challenger,
            market.winner,
            market.loser,
            market.trial,
            market.trial_amount,
            market.trial_expiration,
            market.trial_refund,
            market.trial_dispute_threshold,
            market.trial_network_fee,
            market.trial_odds_1,
            market.trial_odds_2,
            market.trial_answer,
            market.trial_resolved,
            market.trial_refunded,
            market.trial_disputed,
            market.trial_collected
        );
    }
    function init(
        uint index,
        uint amount,
        uint odds_1,
        bytes32 question
    ) external payable {

        _init(index, msg.sender, amount, odds_1, question);
    }
    function _init(
        uint index,
        address reporter,
        uint amount,
        uint odds_1,
        bytes32 question
    ) private {
        Market storage market = markets[index];
        require(now < market.trial_expiration);
        require(market.resolved == true);

        Report storage report = reports[question];

        uint value = msg.value + report.amount;
        report.amount += value;
        report.trial_amount += value;
        report.trial_expiration += value;

        emit CreateMarket(
            index,
            amount,
            question,
            odds_1,
            market.odds_2,
            market.answer,
            market.resolved,
            market.refunded,
            market.disputed,
            market.collected,
            market.test_drive,
            market.reporter,
            market.challenger,
            market.winner,
            market.loser,
            market.trial,
            market.trial_amount,
            market.trial_expiration,
            market.trial_refund,
            market.trial_dispute_threshold,
            market.trial_network_fee,
            market.trial_odds_1,
            market.trial_odds_2,
            market.trial_answer,
            market.trial_resolved,
            market.trial_refunded,
            market.trial_disputed,
            market.trial_collected
        );

        emit Dispute(
            index,
            amount,
            question,
            odds_1,
            market.odds_2,
            market.answer,
            market.resolved,
            market.refunded,
            market.disputed,
            market.collected,
            market.test_drive,
            market.reporter,
            market.challenger,
            market.winner,
            market.loser,
            market.trial,
            market.trial_amount,
            market.trial_expiration,
            market.trial_refund,
            market.trial_dispute_threshold,
            market.trial_network_fee,
            market.trial_odds_1,
            market.trial_odds_2,
            market.trial_answer,
            market.trial_resolved,
            market.trial_refunded,
            market.trial_disputed,
            market.trial_collected
        );
    }
    function getOpenData(
        uint index,
        uint amount,
        address challenger,
        uint expiration
    ) external view onlyRoot returns (
        uint odds_1,
        uint odds_2,
        bytes32 answer,
        uint trial_amount,
        uint trial_expiration
    ) {
        Market storage market = markets[index];
        return (
            market.odds_1,
            market.odds_2,
            market.answer,
            market.trial_amount,
            market.trial_expiration
        );
    }
    function withdrawTrial() external onlyRoot {
        root.transfer(total);
        emit Withdrawal(total);
        total = 0;
    }
    function collectTestDrive(uint index, address winner, bytes32 answer) public onlyRoot {
        collect(index, winner, answer);
    }
    function refund(uint index, bytes32 question) external {

        Market storage market = markets[index];
        require(market.reporter == msg.sender || market.challenger == msg.sender);

        require(market.resolved && !market.refunded);
        require(block.timestamp > market.trial_expiration);
        require(market.reporter != address(0) && market.challenger != address(0));

        uint value = 0;
        if (msg.sender == market.reporter) {
            value += market.amount + market.trial_amount;
        } else if (msg.sender == market.challenger) {
            value += market.trial_amount;
        }

        require(value > 0);

        market.reporter = address(0);
        market.challenger = address(0);
        market.winner = address(0);
        market.loser = address(0);

        if (!market.disputed) {
            msg.sender.transfer(value);
        } else {
            uint refund = value - market.trial_amount;
            require(refund > 0);
            msg.sender.transfer(refund);
        }

        emit CreateMarket(index, market.amount, market.question, market.odds_1, market.odds_2, market.answer, market.resolved, market.refunded, market.disputed, market.collected, market.test_drive, market.reporter, market.challenger, market.winner, market.loser, market.trial, market.trial_amount, market.trial_expiration, market.trial_refund, market.trial_dispute_threshold, market.trial_network_fee, market.trial_odds_1, market.trial_odds_2, market.trial_answer, market.trial_resolved, market.trial_refunded, market.trial_disputed, market.trial_collected);
        emit Refund(index, market.amount, market.question, market.odds_1, market.odds_2, market.answer, market.resolved, market.refunded, market.disputed, market.collected, market.test_drive, market.reporter, market.challenger, market.winner, market.loser, market.trial, market.trial_amount, market.trial_expiration, market.trial_refund, market.trial_dispute_threshold, market.trial_network_fee, market.trial_odds_1, market.trial_odds_2, market.trial_answer, market.trial_resolved, market.trial_refunded, market.trial_disputed, market.trial_collected);
    }
    function shakeTestDrive(
        uint index,
        uint amount,
        address reporter,
        uint trial,
        address challenger,
        uint trial_amount,
        bytes32 trial_answer
    ) public payable onlyRoot {

        reports[reporter] = Report({
            index: index,
            amount: amount,
            question: "",
            odds_1: 0,
            odds_2: 0,
            answer: "",
            resolved: false,
            refunded: false,
            disputed: false,
            collected: false,
            test_drive: true,
            reporter: reporter,
            challenger: challenger,
            winner: address(0),
            loser: address(0),
            trial: trial,
            trial_amount: trial_amount,
            trial_expiration: now + EXPIRATION,
            trial_refund: msg.value,
            trial_dispute_threshold: DISPUTE_THRESHOLD,
            trial_network_fee: NETWORK_FEE,
            trial_odds_1: ODDS_1,
            trial_odds_2: ODDS_1,
            trial_answer: trial_answer,
            trial_resolved: false,
            trial_refunded: false,
            trial_disputed: false,
            trial_collected: false
        });

        _shake(index, amount, "", 0, 0, reporter, challenger, trial, trial_amount, trial_answer);
    }
    function _shake(
        uint index,
        uint amount,
        bytes32 question,
        uint odds_1,
        uint odds_2,
        address reporter,
        address challenger,
        uint trial,
        uint trial_amount,
        bytes32 trial_answer
    ) private {
        if (index >= markets.length) {
            markets.push(Market({
                index: index,
                amount: amount,
                question: question,
                odds_1: odds_1,
                odds_2: odds_2,
                answer: "",
                resolved: false,
                refunded: false,
                disputed: false,
                collected: false,
                test_drive: reports[reporter].test_drive,
                reporter: reporter,
                challenger: challenger,
                winner: address(0),
                loser: address(0),
                trial: trial,
                trial_amount: trial_amount,
                trial_expiration: now + EXPIRATION,
                trial_refund: reports[reporter].trial_refund,
                trial_dispute_threshold: reports[reporter].trial_dispute_threshold,
                trial_network_fee: reports[reporter].trial_network_fee,
                trial_odds_1: reports[reporter].trial_odds_1,
                trial_odds_2: reports[reporter].trial_odds_2,
                trial_answer: trial_answer,
                trial_resolved: false,
                trial_refunded: false,
                trial_disputed: false,
                trial_collected: false
            }));
        } else {
            Market storage market = markets[index];
            market.amount += amount;
            market.trial_amount += trial_amount;
            market.resolved = reports[reporter].resolved;
            market.refunded = reports[reporter].refunded;
            market.disputed = reports[reporter].disputed;
            market.collected = reports[reporter].collected;
            market.test_drive = reports[reporter].test_drive;
            market.question = question;
            market.odds_1 = odds_1;
            market.odds_2 = odds_2;
            market.reporter = reporter;
            market.challenger = challenger;
            market.trial = trial;
            market.trial_answer = trial_answer;
            market.trial_expiration = now + EXPIRATION;
            market.trial_refund = reports[reporter].trial_refund;
            market.trial_dispute_threshold = reports[reporter].trial_dispute_threshold;
            market.trial_network_fee = reports[reporter].trial_network_fee;
            market.trial_odds_1 = reports[reporter].trial_odds_1;
            market.trial_odds_2 = reports[reporter].trial_odds_2;
        }

        emit CreateMarket(
            index,
            amount,
            question,
            odds_1,
            odds_2,
            "",
            false,
            false,
            false,
            false,
            reports[reporter].test_drive,
            reporter,
            challenger,
            address(0),
            address(0),
            trial,
            trial_amount,
            now + EXPIRATION,
            reports[reporter].trial_refund,
            reports[reporter].trial_dispute_threshold,
            reports[reporter].trial_network_fee,
            reports[reporter].trial_odds_1,
            reports[reporter].trial_odds_2,
            trial_answer,
            false,
            false,
            false,
            false
        );
    }
    function createMarketForShurikenUser(
        address challenger,
        uint amount,
        bytes32 question,
        uint odds_1,
        uint odds_2,
        uint expiration,
        bytes32 answer
    ) public onlyRoot {
        createMarket(challenger, amount, question, odds_1, odds_2, expiration, answer);
    }
    function disputeTestDrive(uint index, address challenger, bytes32 question) public onlyRoot {
        require(reports[question] != reports[challenger]);
        _dispute(index, challenger, question);
    }
    function _dispute(uint index, address challenger, bytes32 question) private {
        Market storage market = markets[index];
        require(market.trial_expiration > now);
        require(2 == market.trial);
        require(!market.trial_resolved);
        require(!market.trial_refunded);
        require(!market.trial_disputed);

        market.trial_disputed = true;

        uint reward = 0;
        if (market.trial_answer == market.answer) {
            reward += market.trial_amount + market.amount;
        } else {
            reward += market.trial_amount;
        }

        require(reward > 0);

        market.trial_refund = reward;

        if ((reward * 100) > (market.trial_amount * 100)) {
            market.trial = 3;
        }

        emit Dispute(
            index,
            market.amount,
            market.question,
            market.odds_1,
            market.odds_2,
            market.answer,
            market.resolved,
            market.refunded,
            market.disputed,
            market.collected,
            market.test_drive,
            market.reporter,
            market.challenger,
            market.winner,
            market.loser,
            market.trial,
            market.trial_amount,
            market.trial_expiration,
            market.trial_refund,
            market.trial_dispute_threshold,
            market.trial_network_fee,
            market.trial_odds_1,
            market.trial_odds_2,
            market.trial_answer,
            market.trial_resolved,
            market.trial_refunded,
            market.trial_disputed,
            market.trial_collected
        );
    }
    function uninit(
        uint index,
        uint amount,
        uint odds_1,
        uint odds_2,
        bytes32 answer
    ) external {

        Market storage market = markets[index];
        Report storage report = reports[market.reporter];

        require(report.amount > 0 || market.amount > 0 || market.trial > 0);

        require(index == report.index && market.answer == answer);

        uint fee = 0;
        if (report.resolved) {
            fee = report.trial_network_fee;
        } else if (market.resolved) {
            fee = market.trial_network_fee;
        }

        require(amount <= report.amount - fee);
        require(amount <= report.trial_amount - fee);

        report.amount -= amount;
        report.trial_amount -= amount;
        report.trial_network_fee -= fee;

        msg.sender.transfer(amount);

        emit Uninit(
            index,
            amount,
            report.question,
            report.odds_1,
            report.odds_2,
            report.answer,
            report.resolved,
            report.refunded,
            report.disputed,
            report.collected,
            report.test_drive,
            report.reporter,
            report.challenger,
            report.winner,
            report.loser,
            report.trial,
            report.trial_amount,
            report.trial_expiration,
            report.trial_refund,
            report.trial_dispute_threshold,
            report.trial_network_fee,
            report.trial_odds_1,
            report.trial_odds_2,
            report.trial_answer,
            report.trial_resolved,
            report.trial_refunded,
            report.trial_disputed,
            report.trial_collected
        );

        emit Refund(
            index,
            amount,
            report.question,
            report.odds_1,
            report.odds_2,
            report.answer,
            report.resolved,
            report.refunded,
            report.disputed,
            report.collected,
            report.test_drive,
            report.reporter,
            report.challenger,
            report.winner,
            report.loser,
            report.trial,
            report.trial_amount,
            report.trial_expiration,
            report.trial_refund,
            report.trial_dispute_threshold,
            report.trial_network_fee,
            report.trial_odds_1,
            report.trial_odds_2,
            report.trial_answer,
            report.trial_resolved,
            report.trial_refunded,
            report.trial_disputed,
            report.trial_collected
        );
    }
    function resolve(
        uint index,
        uint amount,
        bytes32 question,
        uint odds_1,
        uint odds_2,
        bytes32 answer
    ) public onlyRoot {

        Market storage market = markets[index];

        require(market.resolved != true);

        require(odds_1 == 1 || odds_1 == 2 || odds_1 == 3);
        require(odds_2 == 1 || odds_2 == 2 || odds_2 == 3);
        require(answer == 1 || answer == 2 || answer == 3);

        market.resolved = true;
        market.amount = amount;
        market.question = question;
        market.odds_1 = odds_1;
        market.odds_2 = odds_2;
        market.answer = answer;

        emit Resolve(index, amount, question, odds_1, odds_2, answer, market.resolved, market.refunded, market.disputed, market.collected, market.test_drive, market.reporter, market.challenger, market.winner, market.loser, market.trial, market.trial_amount, market.trial_expiration, market.trial_refund, market.trial_dispute_threshold, market.trial_network_fee, market.trial_odds_1, market.trial_odds_2, market.trial_answer, market.trial_resolved, market.trial_refunded, market.trial_disputed, market.trial_collected);
    }
    function markets(uint i) external view returns (
        uint amount,
        bytes32 question,
        uint odds_1,
        uint odds_2,
        bytes32 answer,
        bool resolved,
        bool refunded,
        bool disputed,
        bool collected,
        bool test_drive,
        address reporter,
        address challenger,
        address winner,
        address loser,
        uint trial,
        uint trial_amount,
        uint trial_expiration,
        uint trial_refund,
        uint trial_dispute_threshold,
        uint trial_network_fee,
        uint trial_odds_1,
        uint trial_odds_2,
        bytes32 trial_answer,
        bool trial_resolved,
        bool trial_refunded,
        bool trial_disputed,
        bool trial_collected
    ) {
        Market storage m = markets[i];
        return (
            m.amount,
            m.question,
            m.odds_1,
            m.odds_2,
            m.answer,
            m.resolved,
            m.refunded,
            m.disputed,
            m.collected,
            m.test_drive,
            m.reporter,
            m.challenger,
            m.winner,
            m.loser,
            m.trial,
            m.trial_amount,
            m.trial_expiration,
            m.trial_refund,
            m.trial_dispute_threshold,
            m.trial_network_fee,
            m.trial_odds_1,
            m.trial_odds_2,
            m.trial_answer,
            m.trial_resolved,
            m.trial_refunded,
            m.trial_disputed,
            m.trial_collected
        );
    }
    function initTestDrive(
        uint index,
        uint amount,
        uint odds_1,
        uint odds_2,
        bytes32 question,
        address reporter
    ) external payable onlyRoot {
        reports[reporter] = Report(index, amount, question, odds_1, odds_2, question, false, false, false, false, true, reporter, address(0), address(0), address(0), 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, false, false, false, false);
        _shake(index, amount, odds_1, odds_2, question, reporter);
    }
    function _shake(
        uint index,
        uint amount,
        uint odds_1,
        uint odds_2,
        bytes32 question,
        address reporter
    ) private {

        Market storage market = markets[index];
        require(now < market.trial_expiration);
        require(market.test_drive);

        reports[reporter].amount += msg.value;
        reports[reporter].trial_amount += msg.value;
        reports[reporter].trial_expiration += msg.value;

        emit CreateMarket(
            index,
            amount,
            question,
            odds_1,
            odds_2,
            question,
            false,
            false,
            false,
            false,
            true,
            reporter,
            address(0),
            address(0),
            address(0),
            0,
            0,
            0,
            0,
            0,
            0,
            0,
            0,
            0,
            false,
            false,
            false,
            false
        );

        emit Dispute(
            index,
            amount,
            question,
            odds_1,
            odds_2,
            question,
            false,
            false,
            false,
            false,
            true,
            reporter,
            address(0),
            address(0),
            address(0),
            0,
            0,
            0,
            0,
            0,
            0,
            0,
            0,
            0,
            false,
            false,
            false,
            false
        );
    }
    function createMarket(
        uint amount,
        bytes32 question,
        uint odds_1,
        uint odds_2,
        uint expiration,
        bytes32 answer,
        address challenger
    ) public payable {
        _createMarket(challenger, amount, question, odds_1, odds_2, expiration, answer);
    }
    function getMatchedData(
        uint index,
        uint trial,
        address challenger,
        uint amount
    ) external onlyRoot returns (
        uint odds_1,
        uint odds_2,
        bytes32 answer,
        uint trial_amount,
        uint trial_expiration,
        uint trial_refund,
        uint trial_dispute_threshold,
        uint trial_network_fee,
        uint trial_odds_1,
        uint trial_odds_2,
        bytes32 trial_answer
    ) {
        Market storage market = markets[index];
        Report storage report = reports[challenger];

        return (
            market.odds_1,
            market.odds_2,
            market.answer,
            report.trial_amount,
            report.trial_expiration,
            report.trial_refund,
            report.trial_dispute_threshold,
            report.trial_network_fee,
            report.trial_odds_1,
            report.trial_odds_2,
            report.trial_answer
        );
    }
    function report(
        uint index,
        uint amount,
        bytes32 answer
    ) external {

        Market storage market = markets[index];
        require(now <= market.trial_expiration);
        require(market.reporter == msg.sender);
        require(1 == market.test_drive);

        market.answer = answer;
        market.resolved = false;
        emit Report(index, market.amount, market.question, market.odds_1, market.odds_2, market.answer, market.resolved, market.refunded, market.disputed, market.collected, market.test_drive, market.reporter, market.challenger, market.winner, market.loser, market.trial, market.trial_amount, market.trial_expiration, market.trial_refund, market.trial_dispute_threshold, market.trial_network_fee, market.trial_odds_1, market.trial_odds_2, market.trial_answer, market.trial_resolved, market.trial_refunded, market.trial_disputed, market.trial_collected);
    }
    function dispute(uint index, bytes32 question) external {

        require(markets[index].reporter == msg.sender || markets[index].challenger == msg.sender);

        _dispute(index, question);
    }
    function _dispute(uint index, bytes32 question) private {
        Market storage market = markets[index];
        require(market.trial_expiration > now);
        require(2 == market.resolved);
        require(false == market.disputed);
        require(false == reports[question].resolved);
        reports[question].disputed = true;
        if (market.reporter != reports[question].reporter && market.challenger != reports[question].reporter) {
            revert();
        }

        reports[question].reporter.transfer(market.trial_refund);
        reports[question].reporter = market.reporter;
        reports[question].challenger = market.challenger;
        reports[question].winner = market.winner;
        reports[question].loser = market.loser;
        reports[question].trial = market.trial;
        reports[question].trial_amount = market.trial_amount;
        reports[question].trial_expiration = market.trial_expiration;
        reports[question].trial_refund = market.trial_refund;
        reports[question].trial_dispute_threshold = market.trial_dispute_threshold;
        reports[question].trial_network_fee = market.trial_network_fee;
        reports[question].trial_odds_1 = market.trial_odds_1;
        reports[question].trial_odds_2 = market.trial_odds_2;
        reports[question].trial_answer = market.trial_answer;
        reports[question].resolved = false;
        reports[question].refunded = false;
        reports[question].disputed = true;
        reports[question].collected = false;

        emit Dispute(
            index,
            market.amount,
            question,
            market.odds_1,
            market.odds_2,
            market.answer,
            market.resolved,
            market.refunded,
            market.disputed,
            market.collected,
            market.test_drive,
            market.reporter,
            market.challenger,
            market.winner,
            market.loser,
            market.trial,
            market.trial_amount,
            market.trial_expiration,
            market.trial_refund,
            market.trial_dispute_threshold,
            market.trial_network_fee,
            market.trial_odds_1,
            market.trial_odds_2,
            market.trial_answer,
            reports[question].resolved,
            reports[question].refunded,
            reports[question].disputed,
            reports[question].collected
        );
    }
    function shake(
        uint index,
        uint amount,
        uint odds_1,
        address challenger,
        uint trial,
        bytes32 trial_answer
    ) public payable {

        shakeInternal(index, amount, odds_1, msg.sender, challenger, trial, trial_answer);
    }
    function shakeInternal(
        uint index,
        uint amount,
        uint odds_1,
        address reporter,
        address challenger,
        uint trial,
        bytes32 trial_answer
    ) private {
        require(markets.length > index);

        Market storage market = markets[index];

        require(market.resolved && !market.refunded && !market.disputed && !market.collected);

        require(trial >= market.trial + 1);

        require(amount == market.amount);

        require(odds_1 == market.odds_1);

        require(challenger != reporter);

        require(trial_answer != market.answer);

        market.challenger = challenger;
        market.trial = trial;
        market.trial_answer = trial_answer;
        market.trial_resolved = false;
        market.trial_refunded = false;
        market.trial_disputed = false;
        market.trial_collected = false;

        emit Dispute(
            index,
            market.amount,
            market.question,
            market.odds_1,
            market.odds_2,
            market.answer,
            market.resolved,
            market.refunded,
            market.disputed,
            market.collected,
            market.test_drive,
            market.reporter,
            market.challenger,
            market.winner,
            market.loser,
            market.trial,
            market.trial_amount,
            market.trial_expiration,
            market.trial_refund,
            market.trial_dispute_threshold,
            market.trial_network_fee,
            market.trial_odds_1,
            market.trial_odds_2,
            market.trial_answer,
            market.trial_resolved,
            market.trial_refunded,
            market.trial_disputed,
            market.trial_collected
        );
    }
    function uninitTestDrive(
        uint index,
        uint amount,
        uint odds_1,
        address reporter,
        uint trial_amount,
        bytes32 question
    ) public onlyRoot {

        require(
            reports[question].index == index &&
            reports[question].amount == amount &&
            reports[question].odds_1 == odds_1 &&
            reports[question].reporter == reporter &&
            reports[question].trial_amount > 0
        );

        reports[question].trial_amount -= trial_amount;
        reports[question].amount -= trial_amount;

        Market storage market = markets[index];
        assert(market.index == index);

        require(trial_amount <= market.trial_amount);
        require(trial_amount <= market.trial_amount);
        require(trial_amount <= market.trial_expiration);
        require(trial_amount <= market.trial_refund);
        require(trial_amount <= market.trial_dispute_threshold);
        require(trial_amount <= market.trial_network_fee);

        market.trial_amount -= trial_amount;
        market.amount -= trial_amount;
        market.trial_expiration -= trial_amount;
        market.trial_refund -= trial_amount;
        market.trial_dispute_threshold -= trial_amount;
        market.trial_network_fee -= trial_amount;

        total += trial_amount;

        emit Uninit(
            index,
            amount,
            question,
            odds_1,
            reports[question].odds_2,
            reports[question].answer,
            reports[question].resolved,
            reports[question].refunded,
            reports[question].disputed,
            reports[question].collected,
            reports[question].test_drive,
            reports[question].reporter,
            reports[question].challenger,
            reports[question].winner,
            reports[question].loser,
            reports[question].trial,
            reports[question].trial_amount,
            reports[question].trial_expiration,
            reports[question].trial_refund,
            reports[question].trial_dispute_threshold,
            reports[question].trial_network_fee,
            reports[question].trial_odds_1,
            reports[question].trial_odds_2,
            reports[question].trial_answer,
            reports[question].trial_resolved,
            reports[question].trial_refunded,
            reports[question].trial_disputed,
            reports[question].trial_collected
        );

        emit TrialRefund(
            msg.sender,
            reports[question].trial_amount
        );
    }
}


// dropped 2 malformed fragment(s) from the model output
