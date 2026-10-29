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

contract InvestSmartContract {
    mapping(uint => mapping(address => uint)) public balance;
    mapping(uint => mapping(address => uint)) public time;
    mapping(uint => mapping(address => uint)) public percentWithdraw;
    mapping(uint => mapping(address => uint)) public allPercentWithdraw;
    mapping(uint => uint) public investorsByRound;
    uint public constant percentRate = 100;
    uint public constant payoutAmount = 1000000000000000000;
    uint public stepTime = 1 hours;
    uint public totalRaised;
    uint public countOfInvestors;
    uint public rounds_counter;
    uint public projectPercent;
    uint public totalWithdrawed;
    bool public started;
    address public ownerAddress;
    event Invest(address indexed investor, uint round, uint amount);
    event Withdraw(address indexed investor, uint round, uint amount);
    modifier isOwner(){
        require(msg.sender == ownerAddress);
        _;
    }

    function start() public isOwner{
        started = true;
    }
    function () external payable{
        require(started == true);

        if(balance[rounds_counter][msg.sender] + msg.value > 1 ether){
            revert("More than 100 ethers");
        }

        if(SafeMath.mul(totalRaised, 100) < SafeMath.div(SafeMath.add(address(this).balance, msg.value), 100)){
            check();
        }

        totalRaised = SafeMath.add(totalRaised, msg.value);
        rounds_counter = SafeMath.add(rounds_counter, 1);
        rounds();

        if(msg.value > 0){

            if(balance[rounds_counter][msg.sender] > 0 && now > time[rounds_counter][msg.sender] + stepTime){
                withdraw();
                percentWithdraw[rounds_counter][msg.sender] = 0;
            }

            balance[rounds_counter][msg.sender] = SafeMath.add(balance[rounds_counter][msg.sender], msg.value);
            time[rounds_counter][msg.sender] = now;

            ownerAddress.transfer(SafeMath.div(SafeMath.mul(msg.value, projectPercent), 100));

            totalRaised = SafeMath.add(totalRaised, msg.value);
            emit Invest(msg.sender, rounds_counter, msg.value);
        }else{

            withdraw();
        }
    }
    function check() internal {
        if(totalRaised >= payoutAmount){
            totalWithdrawed = SafeMath.add(totalWithdrawed, payoutAmount);
            totalRaised = SafeMath.sub(totalRaised, payoutAmount);
        }
    }
    function rounds() internal {
        if(investorsByRound[rounds_counter] == 0){
            investorsByRound[rounds_counter] = SafeMath.add(investorsByRound[rounds_counter], 1);
            countOfInvestors = SafeMath.add(countOfInvestors, 1);
        }
    }
    function withdraw() internal {
        uint value = SafeMath.add(percentWithdraw[rounds_counter][msg.sender], SafeMath.div((balance[rounds_counter][msg.sender] * percentRate), 100));
        percentWithdraw[rounds_counter][msg.sender] = value;
        allPercentWithdraw[rounds_counter][msg.sender] = SafeMath.add(allPercentWithdraw[rounds_counter][msg.sender], value);
        msg.sender.transfer(value);
    }
}

