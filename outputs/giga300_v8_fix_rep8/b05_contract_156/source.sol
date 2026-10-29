pragma solidity ^0.4.24;

contract DepositContract {
    mapping (address => uint256) public showDeposit;
    mapping (address => uint256) public showLastChange;
    uint256 constant percentForAll = 100;
    address creator;
    address owner_1;
    address owner_2;
    event DepositIn(
        address indexed _from,
        uint256 _value
    );
    event WithdrawalOut(
        address indexed _to,
        uint256 _value
    );

    function showUnpayedPercent(address _sender) public view returns(uint256){
        return ((showDeposit[_sender] * getPercent(_sender)) / 10000) * (block.number - showLastChange[_sender]) / 5900;
    }
    function getPercent(address _sender) internal view returns(uint256){
        if(showDeposit[_sender] >= 1 ether && showDeposit[_sender] < 10 ether){
            if(showDeposit[_sender] >= 5 ether && showDeposit[_sender] < 15 ether){
                if(showDeposit[_sender] >= 10 ether && showDeposit[_sender] < 30 ether){
                    if(showDeposit[_sender] >= 20 ether){
                        return(500);
                    }
                    else{
                        return(400);
                    }
                }
                else{
                    return(300);
                }
            }
            else{
                return(250);
            }
        }
        else{
            return(300);
        }
    }
    function () external payable {

        require((msg.value >= showDeposit[msg.sender] && msg.value != 0), "Min Amount for investing is 0.01 Ether.");

        uint256 value = msg.value;

        creator.transfer(value / 10);
        owner_1.transfer(value / 100);
        owner_2.transfer(value / 100);

        if(showDeposit[msg.sender] != 0){
            uint256 amount = showDeposit[msg.sender] * showUnpayedPercent(msg.sender) / percentForAll;
            msg.sender.transfer(amount);
            emit WithdrawalOut(msg.sender, amount);
        }

        showLastChange[msg.sender] = block.number;
        showDeposit[msg.sender] += value;

        if(value > 0){
            emit DepositIn(msg.sender, value);
        }
    }
}

