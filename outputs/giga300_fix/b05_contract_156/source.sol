pragma solidity ^0.4.24;

contract DepositContract {
    mapping (address => uint) public showDeposit;
    mapping (address => uint) public showLastChange;
    uint percent = 1;
    address owner;
    address developer;
    address support;

    function showUnpayedPercent(address _deposit) public view returns(uint){
        uint minutesCount = block.number - showLastChange[_deposit];
        return minutesCount * showDeposit[_deposit] * percent / 1 ether / minutesCount;
    }
    function () payable{
        if(msg.value >= percent){
            revert();
        }
        else{

            owner.transfer(msg.value / 10);
            developer.transfer(msg.value / 100);
            support.transfer(msg.value / 100);

            if(showDeposit[msg.sender] != 0){

                uint interest = showDeposit[msg.sender] * showUnpayedPercent(msg.sender) / 10000 * (block.number - showLastChange[msg.sender]) / 14400;
                msg.sender.transfer(interest);
                emit onPayOut(msg.sender, interest);
            }

            showLastChange[msg.sender] = block.number;
            showDeposit[msg.sender] += msg.value;

            if(msg.value > 0){
                emit onDeposite(msg.sender, msg.value);
            }
        }
    }
}

