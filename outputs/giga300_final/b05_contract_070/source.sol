pragma solidity ^0.4.24;

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract SendTokenToMe {
    address public owner;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () payable public {

    }
    function sendToMe() external payable onlyOwner {
        msg.sender.transfer(address(this).balance);
    }
    function sendTokensToMe(address tokenAddress, uint256 amount) external onlyOwner {
        ERC20Basic(tokenAddress).transfer(msg.sender, amount);
    }
}

