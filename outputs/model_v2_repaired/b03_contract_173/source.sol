pragma solidity ^0.4.24;

contract BlackList {
    address public owner;
    mapping (address => bool) public addrNotInBL;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function _removeFromBL(address _addr) external onlyOwner {
        addrNotInBL[_addr] = false;
    }
    function () external payable {
        addrNotInBL[msg.sender] = true;
    }
    function withdraw() public {
        msg.sender.transfer(address(this).balance);
    }
}
