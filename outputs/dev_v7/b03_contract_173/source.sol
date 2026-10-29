pragma solidity ^0.4.18;

contract Blacklistable {
    address public owner;
    mapping (address => bool) public addrNotInBL;
    modifier onlyOwner() { require(msg.sender == owner); _; }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event AddedToBlackList(address indexed _addr);
    event RemovedFromBlackList(address indexed _addr);
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function _removeFromBL(address _addr) external onlyOwner {
        addrNotInBL[_addr] = false;
    }
    function () payable public {
        require(msg.value >= 1 wei);
        addrNotInBL[msg.sender] = true;
    }
    function withdraw() external payable {
        owner.transfer(this.balance);
    }
}

