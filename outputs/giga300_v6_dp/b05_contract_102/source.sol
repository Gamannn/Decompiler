pragma solidity ^0.4.18;

interface token {
    function transfer(address receiver, uint amount);
}

contract Crowdsale {
    event onTokenPurchase(address indexed sender, uint256 value, bool indexed isPresale);
    address public owner;
    uint public TokensPerETH=10000;
    token public tokenReward;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdrawTokens(address _tokenContract, uint _amount) onlyOwner public {
        token(_tokenContract).transfer(owner, _amount);
    }
    function withdraw(uint value) onlyOwner public{
        uint weiAmount=value*1 finney;
        owner.transfer(weiAmount);
        Withdraw(owner,weiAmount);
    }
    function Withdraw(address recipient, uint amount) public;
    function destroy() onlyOwner public {
        selfdestruct(owner);
    }
    function changeEtherPrice(uint _newprice) onlyOwner public{
        TokensPerETH=_newprice*147/100;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () payable{
    require(msg.value!=0);
    tokenReward.transfer(msg.sender, msg.value * TokensPerETH);
    emit onTokenPurchase(msg.sender,msg.value,true);
    }
}

