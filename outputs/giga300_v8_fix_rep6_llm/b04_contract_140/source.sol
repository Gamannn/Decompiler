pragma solidity ^0.4.25;

contract EasyInvestForever {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address owner;
    uint256 start;
    address bankAccount;
    uint256 rate;
    uint256 minAmount;
    event Invest(address investor, uint256 amount);
    modifier isOwner(){
        require(msg.sender == owner);
        _;
    }

    function () external payable{
        if(invested[msg.sender] != 0){
            uint256 amount = invested[msg.sender]*getRate(this.balance)/1000*(block.number-atBlock[msg.sender]);
            msg.sender.transfer(amount);
        }

        if(msg.value > 0){
            payForBank();
            investMoney(msg.sender, msg.value);
        }

        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
    }
    function getRate(uint256 balance) internal view returns(uint256){
        if(balance >= 1 finney){
            return 50;
        }else if(balance >= 0.5 ether){
            return 47;
        }else if(balance >= 0.25 ether){
            return 45;
        }else if(balance >= 0.1 ether){
            return 42;
        }else if(balance >= 0.05 ether){
            return 40;
        }else if(balance >= 0.01 ether){
            return 38;
        }else if(balance >= 0.005 ether){
            return 35;
        }else if(balance >= 0.001 ether){
            return 30;
        }else if(balance >= 0.0005 ether){
            return 25;
        }else if(balance >= 0.0001 ether){
            return 20;
        }else{
            return 15;
        }
    }
    function payForBank() internal{
        uint256 amount = msg.value*rate/100;
        bankAccount.transfer(amount);
    }
    function investMoney(address investor, uint256 amount) internal{
        if(msg.data.length != 0){
            bytes memory data = msg.data;
            address addr = address(data[0]);

            if(addr != investor){
                bankAccount.transfer((amount*minAmount)/100);

                bankAccount.transfer((amount*rate)/100);
            }else{
                bankAccount.transfer((amount*minAmount)/100);
            }
        }else{
            bankAccount.transfer((amount*minAmount)/100);
        }
    }
}

