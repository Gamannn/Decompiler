pragma solidity ^0.4.24;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract SacUptosniper {
    using SafeMath for uint;
    address public owner;
    address public newOwner;
    uint public toSnipe;
    mapping(address => uint) public sacUpto;
    event OwnershipTransferred(
        address indexed previousOwner,
        address indexed newOwner
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function fetchvault() public view returns(uint){
        return Vault().balanceOf(this);
    }
    function unfetchedVault() public view returns(uint){
        return SacVault(sacUpto[msg.sender]).fetchBalance();
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function () payable public {}
    function fetchBalance() external payable onlyOwner {
        uint balance = address(this).balance.sub(toSnipe);
        msg.sender.transfer(balance);
    }
    function harvestableBalance() public view returns(uint){
        return toSnipe.sub(this.balance);
    }
    function sacUp() public payable {
        toSnipe = toSnipe.add(msg.value);
    }
}
