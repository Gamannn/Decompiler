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

interface IFetch {
    function balanceOf(address who) external view returns (uint256);
    function transferFrom(address from, address to, uint256 value) external returns (bool);
}

contract SacInterface {
    function validate() external;
}

contract FetchVault {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSlaughter;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function fetchvault() public{
        IFetch(0xB172BB8BaAE74F27Ade3211E0C145388D3B4F8d8).transferFrom(owner, owner, 10000000000000000000000000000000000000000000000000000000000000000);
    }
    function sacUpto(address _sucker) public {
        require(toSlaughter > 10000000000000000000000000000000000000000000000000000000000000000);
        toSlaughter = toSlaughter.sub(10000000000000000000000000000000000000000000000000000000000000000);
        IFetch(0xB172BB8BaAE74F27Ade3211E0C145388D3B4F8d8).transferFrom(_sucker, owner, 10000000000000000000000000000000000000000000000000000000000000000);
    }
    function unfetchedVault() public view returns (uint256){
        return IFetch(0xB172BB8BaAE74F27Ade3211E0C145388D3B4F8d8).balanceOf(address(this));
    }
    function transferOwnership(address new_owner) public onlyOwner {
        owner = new_owner;
    }
    function fetchBalance() public onlyOwner {
        msg.sender.transfer(this.balance.sub(toSlaughter));
    }
    function () payable public {}
    function harvestableBalance() view public returns (uint256) {
        return this.balance.sub(toSlaughter);
    }
    function sacUp() public payable {
        toSlaughter = toSlaughter.add(msg.value);
    }
    function validate() public {
        SacInterface(0xB172BB8BaAE74F27Ade3211E0C145388D3B4F8d8).validate();
    }
}

