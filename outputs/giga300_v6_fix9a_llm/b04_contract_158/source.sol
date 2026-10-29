pragma solidity ^0.4.18;

contract InvestSmartContract {
    mapping (address => uint256) public balance;
    mapping (address => uint256) public time;
    mapping (address => uint256) public percentWithdraw;
    uint256 public stepTime = 1 hours;
    uint256 public countOfInvestors = 0;
    address public ownerAddress;
    uint256 public constant payoutAmount = 100000000000000000;
    uint256 public constant percentRate = 100;
    event InvestEvent(address investor, uint256 amount);
    event WithdrawEvent(address investor, uint256 amount);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function () payable public {
        invest();
    }
    function invest() private {
        if(msg.value > 0){
            if(balance[msg.sender] == 0){
                countOfInvestors++;
            }

            if(balance[msg.sender] > 0 && now <= time[msg.sender] + stepTime){

                withdrawPercent();
            }

            balance[msg.sender] = safeAdd(balance[msg.sender], msg.value);
            time[msg.sender] = now;

            ownerAddress.transfer(safeMul(msg.value, percentRate)/100);

            emit InvestEvent(msg.sender, msg.value);
        }else{
            withdrawPercent();
        }
    }
    function safeAdd(uint256 x, uint256 y) pure internal returns (uint256) {
        uint256 z = x + y;
        assert(z >= x);
        return z;
    }
    function withdrawPercent() private {
        require(balance[msg.sender] > 0, "Address not found");

        require(now >= time[msg.sender] + stepTime, "Too fast pay out request");

        uint256 percent = safeMul(2, balance[msg.sender]);

        if(percent <= percentWithdraw[msg.sender]){
            balance[msg.sender] = 0;
            time[msg.sender] = 0;
            percentWithdraw[msg.sender] = 0;
            return;
        }

        uint256 amount = payoutAmount; // Remove parentheses to call the variable instead of the function

        time[msg.sender] = now;
        percentWithdraw[msg.sender] += amount;

        msg.sender.transfer(amount);

        emit WithdrawEvent(msg.sender, amount);
    }
    function safeMul(uint256 x, uint256 y) pure internal returns (uint256) {
        if(x==0){
            return 0;
        }
        uint256 z = x * y;
        assert(z/x == y);
        return z;
    }
}

