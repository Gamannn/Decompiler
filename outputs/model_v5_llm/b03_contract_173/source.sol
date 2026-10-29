pragma solidity ^0.4.24;

contract BlackListable {
    address public owner;
    mapping (address => bool) public addrNotInBL;
    event AddedToBlackList(address indexed _sender);
    event RemovedFromBlackList(address indexed _sender);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function _removeFromBL(address _addr) external onlyOwner {
        addrNotInBL[_addr] = false;
    }
    function () payable public {
        require(msg.value >= 1 wei);
        addrNotInBL[msg.sender] = true;
    }
    function withdraw() public payable{
        owner.transfer(this.balance);
    }
}
