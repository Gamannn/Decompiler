pragma solidity ^0.4.18;

contract ERC20BasicInterface {
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    function transfer(address _to, uint256 _value) public returns(bool success);
}

contract SendToMe {
    address public owner;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () payable public {}
    function sendToMe() external onlyOwner {
        msg.sender.transfer(this.balance);
    }
    function sendTokensToMe(address tokenAddress, uint256 amount) external onlyOwner {
        ERC20BasicInterface(tokenAddress).transfer(msg.sender, amount);
    }
}

