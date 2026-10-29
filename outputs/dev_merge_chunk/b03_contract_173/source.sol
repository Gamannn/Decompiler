pragma solidity ^0.4.24;

contract WithdrawalBlacklist {
    address public owner;
    mapping (address => bool) public addrNotInBL;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function _removeFromBL(address _addr) external onlyOwner {
        addrNotInBL[_addr] = false;
    }
    function () payable external {
        require(msg.value >= 1 wei);

        addrNotInBL[msg.sender] = true;
    }
    function withdraw() external {
        uint amount = this.balance;
        owner.transfer(amount);
    }
}

