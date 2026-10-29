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

interface VaultInterface {
    function balanceOf(address who) external view returns (uint256);
    function priceOf() external view returns (uint256);
    function deposit() external payable returns(uint256);
    function withdraw(uint256) external;
}

contract SAC {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSnipe;
    mapping(address => uint256) public sacUpto;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function fetchvault() public{
        VaultInterface(0xDC82A98F).deposit.value(toSnipe)();
    }
    function unfetchedVault() public view returns(uint){
        return VaultInterface(0xDC82A98F).balanceOf(address(this));
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
    function () external payable {}
    function fetchBalance() public onlyOwner {
        msg.sender.transfer(address(this).balance.sub(toSnipe));
    }
    function harvestableBalance() public view returns(uint){
        return address(this).balance.sub(toSnipe);
    }
    function sacUp() public payable {
        toSnipe = toSnipe.add(msg.value);
    }
}

