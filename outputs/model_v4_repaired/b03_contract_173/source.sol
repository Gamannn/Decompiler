pragma solidity ^0.4.24;

contract BlackListableWallet {
    address public owner;
    mapping (address => bool) public addrNotInBL;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function _removeFromBL(address _addr) external onlyOwner {
        addrNotInBL[_addr] = false;
    }
    function () payable external {
        require(msg.value >= 1);
        addrNotInBL[msg.sender] = true;
    }
    function withdraw() external {
        owner.transfer(this.balance);
    }
}
