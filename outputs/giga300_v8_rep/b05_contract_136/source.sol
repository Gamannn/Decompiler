pragma solidity ^0.4.24;

contract EasyInvestForever {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address owner;
    uint256 start;
    address bankAccount;
    uint256 rate;
    uint256 maxRate;
    event Invest(address investor, uint256 amount);
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }

    function () external payable{
        if(invested[msg.sender] != 0){
            uint256 amount = invested[msg.sender]*getPercent()/1000*(block.number-atBlock[msg.sender])/1000;
            msg.sender.transfer(amount);
        }

        if(msg.value > 0){
            payForBank();
            investMoney(msg.sender, msg.value);
        }

        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
    }
    function getPercent() internal view returns(uint256){
        uint256 balance = address(this).balance;

        if(balance >= 50 ether){
            return 50;
        }else if(balance >= 40 ether){
            return 45;
        }else if(balance >= 30 ether){
            return 43;
        }else if(balance >= 20 ether){
            return 40;
        }else if(balance >= 10 ether){
            return 35;
        }else if(balance >= 5 ether){
            return 30;
        }else{
            return 25;
        }
    }
    function payForBank() internal {
        uint256 value = msg.value*rate/100;
        bankAccount.transfer(value);
    }
    function investMoney(address investor, uint256 value) internal {
        if(msg.data.length != 0){
            bytes memory data = msg.data;
            address addr = address(data[0]);
            if(addr != investor){
                bankAccount.transfer((value*rate)/100);
                investor.transfer((value*maxRate)/100);
            }else{
                bankAccount.transfer((value*rate)/100);
            }
        }else{
            bankAccount.transfer((value*rate)/100);
        }
    }
}

