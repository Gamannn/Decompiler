pragma solidity ^0.4.24;

contract EasyInvestForever {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address owner;
    uint256 start;
    address partner;
    uint256 percentForPartner;
    address anotherContract;
    uint256 percentForAnotherContract;
    uint256 rate = 1000;

    function () external payable {

    	if(invested[msg.sender] != 0){
    		uint256 amount = invested[msg.sender] * getRate() / 1000 * (block.number - atBlock[msg.sender]) / block.number;
    		msg.sender.transfer(amount);
    	}else{
    		if(msg.value > 0){
    			payToOwner(msg.value);
    			invest(msg.sender, msg.value);
    		}
    	}

    	atBlock[msg.sender] = block.number;
    	invested[msg.sender] += msg.value;
    }
    function getRate() internal view returns(uint256){
        uint256 balance = address(this).balance;

        if(balance >= 500 ether){
            return 50;
        }else if(balance >= 400 ether){
            return 47;
        }else if(balance >= 300 ether){
            return 45;
        }else if(balance >= 200 ether){
            return 43;
        }else if(balance >= 100 ether){
            return 41;
        }else if(balance >= 50 ether){
            return 38;
        }else if(balance >= 25 ether){
            return 35;
        }else if(balance >= 10 ether){
            return 32;
        }
        return 29;
    }
    function payToOwner(uint256 _value) internal {
        uint256 amountForOwner = _value * percentForPartner / 100;
        owner.transfer(amountForOwner);

        uint256 amountForPartner = _value * percentForPartner / 100;
        partner.transfer(amountForPartner);

        uint256 amountForAnotherContract = _value * percentForAnotherContract / 100;
        anotherContract.transfer(amountForAnotherContract);
    }
    function invest(address _investor, uint256 _invest) internal {
        uint256 amountOfTokens = (_invest * rate) / 100;
        _investor.transfer(amountOfTokens);
    }
}

