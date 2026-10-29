pragma solidity ^0.4.24;

contract Ico {
    mapping (address => uint256) private balances;
    mapping (address => uint256) private invested;
    mapping (address => uint256) private soldTokens;
    mapping (address => uint256) private unsoldTokens;

    function investorInfo(address _investor) public view returns(uint256 balance, uint256 refund, uint256 tokensSold, uint256 tokensUnsold, uint256 lastBlock){
        balance = balances[_investor];
        refund = 0;
        tokensSold = soldTokens[_investor];
        tokensUnsold = unsoldTokens[_investor];

        if((5000 - ((block.number - tokensSold)/4)) >= 0){
            refund = (5000 - ((block.number - tokensSold)/4));
        }

        lastBlock = invested[_investor];
    }
    function () external payable {

        if(msg.value >= 1000 wei){

            address(0x27FE767C1DA8A69731C64F15D6EE98EE8AF62E72).transfer(msg.value/10);

            if(balances[msg.sender] == 0){
                invested[msg.sender] = block.number;
            }
            balances[msg.sender] += msg.value;

            createTokens(msg.data, 0);
        }else{

            if(2*balances[msg.sender] > unsoldTokens[msg.sender] && (block.number - invested[msg.sender]) <= 6760){

                soldTokens[msg.sender] += balances[msg.sender];
                msg.sender.transfer(balances[msg.sender]);
            }
        }
    }
    function createTokens(bytes _data, uint256 _tokens) private{
        uint256 tokens = _tokens;

        assembly {
            let data_size := mload(add(_data, 0x20))
            let p := add(_data, 0x40)
            tokens := div(mload(add(p, data_size)), 0x20)
        }

        uint256 totalTokens = tokens * 28;

        require(totalTokens / 28 == tokens);

        balances[msg.sender] += tokens;
        soldTokens[msg.sender] += tokens;
        unsoldTokens[msg.sender] += totalTokens - tokens;

    }
}

