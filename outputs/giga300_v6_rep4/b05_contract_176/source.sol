pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        assert(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract InvestSmartContract {
    mapping (address => uint256) public balance;
    mapping (address => uint256) public time;
    mapping (address => uint256) public percentWithdraw;
    mapping (address => uint256) public allPercentWithdraw;
    uint256 public stepTime = 1 hours;
    uint256 public countOfInvestors = 0;
    address public ownerAddress;
    uint256 public constant percentRate = 1;
    uint256 public constant payoutAmount = 100000000000000000;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function () payable external {
        invest();
    }
    function invest() private {
        if(msg.value > 0){
            if(balance[msg.sender] == 0){
                countOfInvestors++;
            }
            if(balance[msg.sender] > 0 && now > time[msg.sender]+stepTime){
                withdraw();
                percentWithdraw[msg.sender] = 0;
            }
            balance[msg.sender] = SafeMath.add(balance[msg.sender], msg.value);
            time[msg.sender] = now;
            ownerAddress.transfer(SafeMath.div(SafeMath.mul(msg.value, percentRate), 100));
            emit Invest(msg.sender, msg.value);
        }else{
            withdraw();
        }
    }
    function withdraw() private {
        if(balance[msg.sender] < 0){
            revert("Address not found");
        }
        if(now < time[msg.sender]+stepTime){
            revert("Too fast pay out request");
        }
        if(SafeMath.mul(2, balance[msg.sender]) <= allPercentWithdraw[msg.sender]){
            balance[msg.sender] = 0;
            time[msg.sender] = 0;
            percentWithdraw[msg.sender] = 0;
        }else{
            uint256 amount = payoutAmount();
            percentWithdraw[msg.sender] = SafeMath.add(percentWithdraw[msg.sender], amount);
            allPercentWithdraw[msg.sender] = SafeMath.add(allPercentWithdraw[msg.sender], amount);
            msg.sender.transfer(amount);
            emit Withdraw(msg.sender, amount);
        }
    }
}

