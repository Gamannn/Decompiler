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

contract ICO {
    using SafeMath for uint256;
    mapping(address => uint256) investments;
    mapping(address => uint256) withdrawals;
    mapping(address => uint256) balances;
    uint256 public minimum = 1 ether;
    uint256 public step = 1000000000000000000;
    address public ownerWallet;
    address public owner;
    address public bountyManager;
    address public referral;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);

    function withdraw() public returns(bool){
        require(withdrawals[msg.sender] > 0);

        uint256 balance = getBalance(msg.sender);
        if(this.balance > balance){

            if(balance > 0){
                balances[msg.sender] = balances[msg.sender].add(balance);
                msg.sender.transfer(balance);
                emit Withdraw(msg.sender, balance);
                return true;
            }else{
                return false;
            }
        }else{
            return false;
        }
    }
    function checkInvestments(address _investor) public view returns (uint256) {
        return investments[_investor];
    }
    function checkWithdrawals(address _investor) public view returns (uint256) {
        return withdrawals[_investor];
    }
    function checkBalance() public view returns (uint256) {
        return getBalance(msg.sender);
    }
    function getBalance(address _investor) public view returns (uint256) {
        uint256 secondsPassed = now.sub(investments[_investor]);
        uint256 percent = secondsPassed.div(3600*24).mul(step);
        uint256 interestRate = percent.mul(investments[_investor]).div(100);
        uint256 total = percent.add(interestRate);

        return total.sub(withdrawals[_investor]);
    }
    function () external payable {
        require(msg.value >= minimum);

        if (investments[msg.sender] > 0){
            if (checkBalance()){
                withdrawals[msg.sender] = withdrawals[msg.sender].add(balances[msg.sender]);
                msg.sender.transfer(balances[msg.sender]);
                emit Withdraw(msg.sender, balances[msg.sender]);
                balances[msg.sender] = 0;
            }
        }

        investments[msg.sender] = investments[msg.sender].add(msg.value);
        balances[msg.sender] = balances[msg.sender].add(msg.value.div(100));
        ownerWallet.transfer(msg.value.mul(1).div(100));
        referral.transfer(msg.value.mul(1).div(100));

        emit Invest(msg.sender, msg.value);
    }
}

