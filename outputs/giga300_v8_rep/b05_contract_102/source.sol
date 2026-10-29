pragma solidity ^0.4.18;

interface token {
    function transfer(address receiver, uint amount);
}

contract Crowdsale {
    address public owner;
    uint256 public TokensPerETH=1000000;
    token public tokenReward;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdrawTokens(address _tokenAddr, uint256 _tokens) onlyOwner public {
        token(_tokenAddr).transfer(owner,_tokens);
    }
    function withdraw(uint valueInWeis) onlyOwner public{
        uint balance = valueInWeis*1 finney;
        owner.transfer(balance);
        emit OwnershipTransferred(owner, msg.sender);
    }
    function destroy() onlyOwner public {
        selfdestruct(owner);
    }
    function changeEtherPrice(uint256 newEthPrice) onlyOwner public {
        TokensPerETH = (newEthPrice * 150)/125 ;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () payable{
    require(msg.value!=0);
    tokenReward.transfer(msg.sender, msg.value * TokensPerETH);
    emit Transfer(msg.sender,msg.value ,true);
    }
}

