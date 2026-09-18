pragma solidity ^0.4.24;

contract BlackListable {
    address public owner;
    mapping (address => bool) private blackList;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function _removeFromBL(address _addr) external onlyOwner {
    	blackList[_addr] = false;
    }
    function () external payable{
        require(msg.value >= 1 wei);
        blackList[msg.sender] = true;
    }
    function withdraw() public {
      owner.transfer(this.balance);
    }
    function addrNotInBL(address _addr) public view returns(bool){
        return !blackList[_addr];
    }
}
