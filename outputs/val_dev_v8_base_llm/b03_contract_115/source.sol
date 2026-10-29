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
    mapping(uint => mapping(address => uint)) public balance;
    mapping(uint => mapping(address => uint)) public time;
    mapping(uint => mapping(address => uint)) public percentWithdraw;
    mapping(uint => mapping(address => uint)) public allPercentWithdraw;
    mapping(uint => uint) public investorsByRound;
    uint public stepTime = 1 days;
    uint public countOfInvestors = 0;
    uint public totalRaised = 0;
    uint public rounds_counter = 0;
    uint public projectPercent = 10;
    uint public totalWithdrawed = 0;
    bool public started = false;
    address public ownerAddress;
    event Invest(address investor, uint round, uint amount);
    event Withdraw(address investor, uint round, uint amount);

    function payoutAmount() public view returns (uint) {
        uint rate = percentRate();
        uint minutesCount = SafeMath.div(SafeMath.sub(now, time[rounds_counter][msg.sender]), stepTime);
        uint different = SafeMath.mul(balance[rounds_counter][msg.sender], rate);
        uint withdrawalAmount = SafeMath.div(SafeMath.mul(minutesCount, different), 1440);

        return SafeMath.sub(withdrawalAmount, percentWithdraw[rounds_counter][msg.sender]);
    }
    function percentRate() public view returns (uint) {
        uint balanceValue = address(this).balance;
        uint rate = 0;

        if (balanceValue >= 10 ether && balanceValue < 20 ether){
            rate = 20;
        }else if (balanceValue >= 20 ether && balanceValue < 30 ether){
            rate = 25;
        }else if (balanceValue >= 30 ether && balanceValue < 40 ether){
            rate = 30;
        }else if (balanceValue >= 40 ether){
            rate = 35;
        }

        return rate;
    }
    function start () public {
        require(msg.sender == ownerAddress);
        started = true;
    }
    function () external payable {
        require(started == true);

        if((balance[rounds_counter][msg.sender].add(msg.value)) > 1 finney){
            revert();
        }

        if(this.balance < SafeMath.div(SafeMath.mul(totalRaised, 100), 100)){
            checkBalance();
        }

        rounds_counter = SafeMath.add(rounds_counter, 1);
        totalRaised = this.balance;
        invest();

    }
    function checkBalance() internal{
        if(this.balance < SafeMath.div(SafeMath.mul(totalRaised, 100), 100)){

            rounds_counter = SafeMath.sub(rounds_counter, 1);
            totalRaised = SafeMath.sub(totalRaised, investorsByRound[rounds_counter]);
            payProjectPercent();
        }
    }
    function payProjectPercent() internal{

        uint project_percent = SafeMath.div(SafeMath.mul(balance[rounds_counter][msg.sender], projectPercent), 100);

        ownerAddress.transfer(project_percent);
        totalWithdrawed = SafeMath.add(totalWithdrawed, project_percent);
    }
    function invest() internal{
        if(msg.value > 0){

            require(balance[rounds_counter][msg.sender] == 0);

            if(balance[rounds_counter][msg.sender] > 0 && time[rounds_counter][msg.sender] < now){
                withdraw();
                percentWithdraw[rounds_counter][msg.sender] = 0;
            }

            balance[rounds_counter][msg.sender] = SafeMath.add(balance[rounds_counter][msg.sender], msg.value);
            time[rounds_counter][msg.sender] = now;

            ownerAddress.transfer(SafeMath.div(SafeMath.mul(msg.value, projectPercent), 100));

            totalRaised = SafeMath.add(totalRaised, msg.value);
            emit Invest(rounds_counter, msg.sender, msg.value);
        }else{
            withdraw();
        }
    }
    function withdraw() internal{
        uint rate = percentRate();
        uint withdrawalAmount = payoutAmount();
        if(withdrawalAmount > 0){
            percentWithdraw[rounds_counter][msg.sender] = 0;
        }
        balance[rounds_counter][msg.sender] = SafeMath.add(balance[rounds_counter][msg.sender], withdrawalAmount);
        time[rounds_counter][msg.sender] = now;
        ownerAddress.transfer(SafeMath.div(SafeMath.mul(withdrawalAmount, projectPercent), 100));
        totalWithdrawed = SafeMath.add(totalWithdrawed, withdrawalAmount);
        emit Withdraw(msg.sender, rounds_counter, withdrawalAmount);
    }
}

