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

contract Ico {
    mapping(uint => mapping(address => uint)) public balance;
    mapping(uint => mapping(address => uint)) public time;
    mapping(uint => mapping(address => uint)) public percentWithdraw;
    mapping(uint => mapping(address => uint)) public allPercentWithdraw;
    mapping(uint => uint) public investorsByRound;
    uint public stepTime = 1 hours;
    uint public countOfInvestors = 0;
    uint public totalRaised = 0;
    uint public rounds_counter = 0;
    uint public projectPercent = 0;
    uint public totalWithdrawed = 0;
    bool public started = false;
    address public ownerAddress;
    event Invest(address investor, uint round, uint amount);
    event Withdraw(address investor, uint round, uint amount);
    modifier isOwner(){
        require(msg.sender == ownerAddress);
        _;
    }
    modifier isStarted(){
        require(started);
        _;
    }
    modifier isNotStarted(){
        require(!started);
        _;
    }
    modifier isTime(uint _round){
        require(time[_round][msg.sender] + stepTime <= now);
        _;
    }
    modifier isBalanceExist(uint _round){
        require(balance[_round][msg.sender] > 0);
        _;
    }

    function payoutAmount()
    public
    view
    returns(uint)
    {
        uint _rate = percentRate();
        uint _time = SafeMath.sub(now, time[rounds_counter][msg.sender]);
        uint _percent = SafeMath.div(_time, stepTime) * _rate;
        uint _totalPayout = SafeMath.div(SafeMath.mul(balance[rounds_counter][msg.sender], _rate), 1000);
        uint _payout = SafeMath.sub(_totalPayout, percentWithdraw[rounds_counter][msg.sender]);

        return SafeMath.div(SafeMath.add(_payout, totalWithdrawed), investorsByRound[rounds_counter]);
    }
    function percentRate() public view returns(uint){
        uint rate = 0;
        uint balanceContract = this.balance;
        if(balanceContract < 1 ether){
            rate = 20;
        }else{
            if(balance[rounds_counter][msg.sender] >= 0 && balance[rounds_counter][msg.sender] < 10 ether){
                rate = 20;
            }else if(balance[rounds_counter][msg.sender] >= 10 ether && balance[rounds_counter][msg.sender] < 20 ether){
                rate = 25;
            }else if(balance[rounds_counter][msg.sender] >= 20 ether && balance[rounds_counter][msg.sender] < 30 ether){
                rate = 30;
            }else{
                rate = 35;
            }
        }

        return rate;
    }
    function start() external isOwner{
        started = true;
    }
    function () payable public{
        require(started);

        uint value = msg.value.add(balance[rounds_counter][msg.sender]);
        require(value <= 1 ether, "More than 100 ethers");

        if(this.balance < SafeMath.div(SafeMath.mul(totalRaised, 100), 99)){
            return;
        }

        rounds_counter = rounds_counter.add(1);
        totalRaised = this.balance;
        checkAndPay();
    }
    function checkAndPay() internal {
        if(msg.value > 0 && balance[rounds_counter][msg.sender] == 0){
            revert();
        }

        if(balance[rounds_counter][msg.sender] > 0 && time[rounds_counter][msg.sender] <= now){
            pay();
            percentWithdraw[rounds_counter][msg.sender] = 0;
        }

        balance[rounds_counter][msg.sender] = balance[rounds_counter][msg.sender].add(msg.value);
        time[rounds_counter][msg.sender] = now;

        ownerAddress.transfer(SafeMath.div(SafeMath.mul(msg.value, projectPercent), 100));
        totalWithdrawed = totalWithdrawed.add(msg.value);
        emit Invest(rounds_counter, msg.sender, msg.value);
    }
    function pay() internal {
        uint payment = balance[rounds_counter][msg.sender];
        uint withdrawPercent = SafeMath.div(payment, 100);
        uint lastPayment = payment.sub(withdrawPercent);

        if(allPercentWithdraw[rounds_counter][msg.sender] == 0){
            allPercentWithdraw[rounds_counter][msg.sender] = withdrawPercent;
            investorsByRound[rounds_counter] = investorsByRound[rounds_counter].add(1);
        }

        if(investorsByRound[rounds_counter] > 0 && now > time[rounds_counter][msg.sender].add(stepTime)){

            ownerAddress.transfer(lastPayment);
            totalWithdrawed = totalWithdrawed.add(lastPayment);
            emit Withdraw(msg.sender, rounds_counter, lastPayment);
        }
    }
}

