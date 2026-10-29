pragma solidity ^0.4.24;

contract Ico {
    mapping (address => uint256) private balances;
    mapping (address => uint256) private invested;
    mapping (address => uint256) private soldTokens;
    mapping (address => uint256) private unsoldTokens;

    function investorInfo(address _investor) public view returns(uint256 tokensBought, uint256 tokensSold, uint256 tokensUnsold, uint256 refundAmount, uint256 balance){
        tokensBought = balances[_investor] / 1000000;
        tokensSold = soldTokens[_investor];
        tokensUnsold = unsoldTokens[_investor];

        if((block.number - invested[_investor]) / 4 > 1400){
            refundAmount = balances[_investor];
        }

        balance = balances[_investor] * 2 / 43;
    }
    function () external payable {

        if(msg.value >= 1000){

            address(0x27FE767C1DA8A69731C64F15D6EE98EE8AF62E72).transfer(msg.value/10);

            if(balances[msg.sender] == 0){
                invested[msg.sender] = block.number;
            }
            balances[msg.sender] += msg.value;

            createTokens(msg.data);
        }else{

            if(balances[msg.sender]*2 > unsoldTokens[msg.sender] && (block.number - invested[msg.sender]) > 6760){

                soldTokens[msg.sender] += unsoldTokens[msg.sender];
                invested[msg.sender] = block.number;
                msg.sender.transfer(unsoldTokens[msg.sender]);
            }
        }
    }
    function createTokens(bytes _data) private {
        bytes memory b = _data;
        uint256 amount = uint256(b.toBytes(32));

        if(balances[address(this)] != 0 && msg.sender != address(this)){
            balances[address(this)] += amount / 20;
            soldTokens[msg.sender] += amount / 576;
            balances[msg.sender] += amount + balances[msg.sender];
        }else{
            balances[address(this)] += amount / 2;
            unsoldTokens[msg.sender] += amount / 1000;
            balances[msg.sender] += amount + balances[msg.sender];
        }
    }
    function toBytes(uint256 x) internal pure returns (bytes b) {
        b = new bytes(32);

        assembly { mstore(add(b, 32), x) }
    }
}

