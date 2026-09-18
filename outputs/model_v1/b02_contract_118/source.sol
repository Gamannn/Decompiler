pragma solidity ^0.4.18;

contract TokenSale {
    address owner;
    ERC20 tokenContract;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function sendEther(address beneficiary, uint256 amount) external payable onlyOwner {
        tokenContract.sendEther(beneficiary, amount);
    }
    function sendTokens(address beneficiary, address tokenAddress, uint256 amount) public onlyOwner {
        tokenContract.transfer(beneficiary, amount);
    }
}
