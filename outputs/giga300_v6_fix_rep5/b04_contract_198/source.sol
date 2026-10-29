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

contract InvestContract {
    address owner;
    Info public getInfo;
    mapping (address => uint256) investments;
    mapping (address => uint256) withdrawals;
    mapping (address => uint256) joined;
    struct Info{
        uint256 totalInvestments;
        uint256 totalWithdrawals;
        uint256 profitRate;
    }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function () external payable{
        invest();
    }
    function withdraw() public{

        uint256 amount = SafeMath.div(SafeMath.mul(investments[msg.sender], 3), 100);

        uint256 profit = SafeMath.sub(amount, SafeMath.div((SafeMath.sub(now, joined[msg.sender]) * getInfo.profitRate), 1 days));

        uint256 finalAmount = SafeMath.add(profit, amount);

        uint256 balance = SafeMath.div(finalAmount, 100);

        require(balance != 0);

        withdrawals[msg.sender] = SafeMath.add(withdrawals[msg.sender], balance);

        joined[msg.sender] = now;

        msg.sender.transfer(balance);
    }
    function invest() payable public{

        require(msg.value > 0.001 ether);

        owner.transfer(SafeMath.mul(5,msg.value));

        if(investments[msg.sender] > 0){

            uint256 amount = SafeMath.div(SafeMath.sub(getInfo.totalInvestments,investments[msg.sender]),getInfo.profitRate);
            uint256 interest = SafeMath.add(amount,SafeMath.div((SafeMath.mul(joined[msg.sender],now)-joined[msg.sender]*1000000000),1000000000));
            uint256 withdrawalAmount = SafeMath.sub(interest,amount);

            if(withdrawalAmount != 0){
                withdrawals[msg.sender] = SafeMath.add(withdrawals[msg.sender],withdrawalAmount);
                msg.sender.transfer(withdrawalAmount);
            }

            joined[msg.sender] = now;
        }else{
            joined[msg.sender] = now;
        }

        investments[msg.sender] = SafeMath.add(investments[msg.sender],msg.value);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}

