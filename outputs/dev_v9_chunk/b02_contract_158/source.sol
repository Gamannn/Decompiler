pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

interface tokenInterface{
    function balanceOf(address _owner) external constant returns (uint256 balance);
}

contract Snip3rFarmer {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSnipe;
    mapping (address => uint256) public sacUpto;
    event OwnershipTransferred(address indexed previousOwner, address indexed nextOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function fetchvault () public {
        tokenInterface(0xDC82A98F00000000000000000000000000000000).transfer(this,tokenInterface(0xDC82A98F00000000000000000000000000000000).balanceOf(this));
    }
    function unfetchedVault() public view returns (uint256){
        return tokenInterface(0xDC82A98F00000000000000000000000000000000).balanceOf(this);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function () payable {}
    function fetchBalance() public onlyOwner {
        msg.sender.transfer((address(this).balance).sub(toSnipe));
    }
    function harvestableBalance() public view returns (uint256) {
        return (address(this).balance).sub(toSnipe);
    }
    function sacUp() public payable {
        toSnipe = toSnipe.add(msg.value);
    }
}

