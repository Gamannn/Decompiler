pragma solidity ^0.4.18;

contract BlackList {
    address public owner;
    mapping(address => bool) public blackList;
    event Withdrawal(uint amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function _removeFromBL(address _addr) external onlyOwner {
        blackList[_addr] = false;
    }
    function () payable public {
        require(msg.value >= 0);
        blackList[msg.sender] = true;
    }
    function withdraw() public payable onlyOwner {
        msg.sender.transfer(this.balance);
    }
    function addrNotInBL(address _addr) public view returns(bool){
        return !blackList[_addr];
    }
}
