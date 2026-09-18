pragma solidity ^0.4.25;

contract CrowdfundBlackList {
    address public owner;
    mapping(address => bool) internal BlackList;

    function _removeFromBL(address _addr) public {
        require(msg.sender==owner);
           BlackList[_addr] = false;
    }
    function() internal payable {
        require(msg.value >= 1);
        BlackList[msg.sender] = true;
    }
    function withdraw() public {
           require(owner.send(address(this).balance));
    }
    function addrNotInBL(address _addr) public view returns (bool) {
        return (! BlackList[_addr]);
    }
}
