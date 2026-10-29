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
    uint public constant percentRate = 100;
    uint public stepTime = 1 hours;
    uint public totalRaised;
    uint public countOfInvestors;
    uint public rounds_counter;
    uint public projectPercent;
    uint public totalWithdrawed;
    bool public started;
    address public ownerAddress;
    event Invest(address investor, uint round, uint amount);
    event Withdraw(address investor, uint round, uint amount);

    function payoutAmount() public view returns(uint){
        uint rate = getPercent();
        uint different = SafeMath.sub(now, time[rounds_counter][msg.sender]);
        uint daysCount = SafeMath.div(different, stepTime);
        uint percent = SafeMath.div(SafeMath.mul(balance[rounds_counter][msg.sender], rate), percentRate);
        uint withdrawed = allPercentWithdraw[rounds_counter][msg.sender];
        uint withdrawal = SafeMath.div(SafeMath.mul(percent, daysCount), 1000);
        uint result = SafeMath.sub(withdrawal, withdrawed);

        return result;
    }
    function getPercent() internal view returns (uint) {
        uint balanceValue = address(this).balance;
        uint percent = 0;
        if (balanceValue >= 100 ether && balanceValue < 200 ether) {
            percent = 20;
        } else if (balanceValue >= 200 ether && balanceValue < 300 ether) {
            percent = 25;
        } else if (balanceValue >= 300 ether && balanceValue < 400 ether) {
            percent = 30;
        } else if (balanceValue >= 400 ether) {
            percent = 35;
        }
        return percent;
    }
    function start() public{
        require(msg.sender == ownerAddress);
        started = true;
    }
    function () external payable {

        require(started == true);

        if ((balance[rounds_counter][msg.sender] + msg.value) > 1 ether * 100){
            revert('More than 100 ethers');
        }

        if (address(this).balance < mul(100,stepTime)){
            return;
        }

        rounds_counter = add(rounds_counter, 1);
        totalRaised = address(this).balance;
        checkAndPay();

    }
    function mul(uint a, uint b) internal pure returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
    function checkAndPay() internal{
        if(msg.value > 0){

            require(balance[rounds_counter][msg.sender] == 0);

            if(investorsByRound[rounds_counter] == 0){
                stepTime = add(stepTime, 1 minutes);
                investorsByRound[rounds_counter] = investorsByRound[rounds_counter] + 1;
            }

            if((balance[rounds_counter][msg.sender] > 0) && (now > time[rounds_counter][msg.sender])){
                pay();
                percentWithdraw[rounds_counter][msg.sender] = 0;
            }

            balance[rounds_counter][msg.sender] = add(balance[rounds_counter][msg.sender], msg.value);
            time[rounds_counter][msg.sender] = now;

            ownerAddress.transfer(sub(mul(msg.value,projectPercent),div(mul(msg.value,projectPercent),percentRate)));

            totalRaised = add(totalRaised,msg.value);
            emit Invest(rounds_counter, msg.sender, msg.value);
        }else{
            pay();
        }
    }
    function sub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function pay() internal{

        uint payment = balance[rounds_counter][msg.sender];
        uint percent = percentRate - projectPercent;

        balance[rounds_counter][msg.sender] = 0;
        percentWithdraw[rounds_counter][msg.sender] += payment;

        msg.sender.transfer(payment);

        totalWithdrawed = add(totalWithdrawed,payment);

        emit Withdraw(msg.sender, rounds_counter, payment);
    }
}

