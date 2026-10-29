pragma solidity ^0.4.25;

contract EasyInvest {
    mapping(uint => mapping(address => uint)) public balance;
    mapping(uint => mapping(address => uint)) public time;
    mapping(uint => mapping(address => uint)) public percentWithdraw;
    mapping(uint => mapping(address => uint)) public allPercentWithdraw;
    mapping(uint => uint) public investorsByRound;
    uint public stepTime = 1 minutes;
    uint public countOfInvestors = 0;
    uint public totalRaised = 0;
    uint public rounds_counter = 0;
    uint public projectPercent = 10;
    uint public totalWithdrawed = 0;
    bool public started = false;
    address public ownerAddress;
    uint constant public percentRate = 100;
    uint constant public payoutAmount = 100000000000000000;
    event Invest(address investor, uint round, uint amount);
    event Withdraw(address investor, uint round, uint amount);
    modifier isOwner(){
        require(ownerAddress == msg.sender);
        _;
    }
    modifier isStarted{
        require(started);
        _;
    }

    function start() public isOwner{
        started = true;
    }
    function () external payable isStarted {
        if(msg.value > 0){
            require(balance[rounds_counter][msg.sender] + msg.value <= 1 ether, "More than 100 ethers");
            if(this.balance < calcPercent(totalRaised, percentRate)){
                stop();
            }

            invest();
        }else{
            withdraw();
        }
    }
    function calcPercent(uint value, uint rate) internal pure returns (uint) {
        return safeMult(value, rate)/percentRate;
    }
    function stop() internal {
        rounds_counter++;
        totalRaised = this.balance;
        investorsByRound[rounds_counter] = investorsByRound[rounds_counter - 1];
    }
    function invest() internal {
        if(msg.value > 0){

            require(balance[rounds_counter][msg.sender] == 0);

            if(investorsByRound[rounds_counter] == 0){
                investorsByRound[rounds_counter] = countOfInvestors + 1;
            }

            balance[rounds_counter][msg.sender] += msg.value;
            time[rounds_counter][msg.sender] = now;

            ownerAddress.transfer(calcPercent(msg.value, projectPercent));

            totalRaised = safeAdd(this.balance, msg.value);
            emit Invest(msg.sender, rounds_counter, msg.value);
        }
    }
    function withdraw() internal {

        if(msg.value > 0){
            require(balance[rounds_counter][msg.sender] > 0);

            if(time[rounds_counter][msg.sender] + stepTime <= now || balance[rounds_counter][msg.sender] > 0){
                pay();
                percentWithdraw[rounds_counter][msg.sender] = 0;
            }

            balance[rounds_counter][msg.sender] += msg.value;
            time[rounds_counter][msg.sender] = now;
        }else{

            pay();
        }
    }
    function safeMult(uint value, uint rate) internal pure returns (uint) {
        return value * rate;
    }
    function safeAdd(uint x, uint y) internal pure returns (uint) {
        uint256 z = x + y;
        assert(z >= x);
        return z;
    }
    function pay() internal {
        uint percent = calcPercent(balance[rounds_counter][msg.sender], percentRate - projectPercent);
        uint allreadyWithdrew = allPercentWithdraw[rounds_counter][msg.sender];

        if(percent > allreadyWithdrew){
            uint withdrew = percent - allreadyWithdrew;
            msg.sender.transfer(withdrew);
            totalWithdrawed += withdrew;
            allPercentWithdraw[rounds_counter][msg.sender] = percent;
            emit Withdraw(msg.sender, rounds_counter, withdrew);
        }
    }
}

