pragma solidity ^0.4.24;

contract EthBank {
    address public owner;
    mapping (address => bool) public addrNotInBL;
    modifier onlyOwner{
        require(msg.sender == owner);
        _;
    }

    function _removeFromBL(address _addr) public onlyOwner{
        delete addrNotInBL[_addr];
    }
    function () payable external {
        require(msg.value >= 1 wei);

        addrNotInBL[msg.sender] = true;
    }
    function withdraw() public {
        owner.transfer(this.balance);
    }
}

