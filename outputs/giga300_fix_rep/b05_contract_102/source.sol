pragma solidity ^0.4.18;

contract Token is ERC20Basic {
    mapping(address => bool) allowed;
}

contract Crowdsale {
    address public owner;
    uint256 public TokensPerETH;
    Token public tokenReward;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdrawTokens(address _to, uint256 _amount) public onlyOwner{
        tokenReward.transfer(_to,_amount);
    }
    function withdraw(uint amountInWeis) public onlyOwner{
        owner.transfer(amountInWeis * 1 ether);
        Withdrawal(owner,amountInWeis*1 ether);
    }
    function destroy() onlyOwner public {
        selfdestruct(owner);
    }
    function changeEtherPrice(uint256 ethprice) onlyOwner public{
        TokensPerETH = ethprice*150/125;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () payable{
        uint256 amount = msg.value;
        tokenReward.transfer(msg.sender, amount * TokensPerETH);
        Transfer(msg.sender, amount, 1);
    }
}

