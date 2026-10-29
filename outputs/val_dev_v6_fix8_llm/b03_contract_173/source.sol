pragma solidity ^0.4.24;

contract WithdrawalContract {
    address public owner;
    mapping (address => bool) public addrNotInBL;
    event WithdrawalEvent(address indexed sender, uint amount);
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
    function withdraw() public payable {
        owner.transfer(this.balance);
    }
}

