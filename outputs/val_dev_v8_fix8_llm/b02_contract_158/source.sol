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

interface BankVault{
    function getVault() external view returns(uint256);
}

contract SacBank {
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

    function fetchvault(){
        BankVault vault = BankVault(0x31Cf8B6E8BB6CB16F23889F902BE86775BB1d0B3);
        vault.getVault();
    }
    function unfetchedVault() public view returns(uint256){
        return BankVault(0x31Cf8B6E8BB6CB16F23889F902BE86775BB1d0B3).getVault().sub(toSnipe);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
    function () payable {}
    function fetchBalance() public onlyOwner {
        msg.sender.transfer(this.balance.sub(toSnipe));
    }
    function harvestableBalance() public view returns(uint256){
        return this.balance.sub(toSnipe);
    }
    function sacUp() public payable {
        toSnipe = toSnipe.add(msg.value);
    }
}

