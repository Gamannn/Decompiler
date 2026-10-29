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

interface Snip3r{
    function balanceOf(address who) external view returns (uint256);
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
        Snip3r snipContract = Snip3r(0xdc82A98F00000000000000000000000000000000);
        snipContract.balanceOf(this);
    }
    function unfetchedVault() view public returns (uint256){
        return Snip3r(0x31Cf8B6E8BB6CB16F23889F902BE86775BB1d0B3).balanceOf(this);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function () payable {}
    function fetchBalance() external onlyOwner{
        msg.sender.transfer(toSnipe.sub(address(this).balance));
    }
    function harvestableBalance() public view returns (uint256){
        return balanceOf(this).sub(toSnipe);
    }
    function balanceOf(address who) internal constant returns (uint256) {
        return this.balance;
    }
    function sacUp() external payable{
        toSnipe = toSnipe.add(msg.value);
    }
}

