pragma solidity ^0.4.24;

contract Wallet {
    address public owner;
    mapping(address => bool) public addrNotInBL;
    modifier onlyOwner { if (msg.sender != owner) revert(); _; }

    function _removeFromBL(address _addr) public onlyOwner {
        addrNotInBL[_addr] = false;
    }
    function () payable public {
        require(msg.value >= 1 wei);
        addrNotInBL[msg.sender] = true;
    }
    function withdraw() public payable {
        owner.transfer(this.balance);
    }
}

