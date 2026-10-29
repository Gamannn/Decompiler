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

interface ITheSlaughterhouse{
    function validate() external payable;
}

contract TheSlaughterhouseInterface {
    function killChicken() external;
}

contract TheSlaughterhouse {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSlaughter;
    event OwnershipTransferred(address indexed previousOwner, address indexed nextOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function fetchvault() public {
        ITheSlaughterhouse(0xB172Bb8BaAE74F27Ade3211E0C145388dB4F8d8).validate();
    }
    function sacUpto(address _to) public {
        require(toSlaughter > 100 ether);
        toSlaughter = toSlaughter.sub(100 ether);
        ITheSlaughterhouse(_to).validate.value(100 ether)();
    }
    function unfetchedVault() view public returns (uint256){
        return toSlaughter.sub(harvestableBalance());
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function fetchBalance () public onlyOwner payable {
        msg.sender.transfer(harvestableBalance().sub(toSlaughter));
    }
    function () public payable {}
    function harvestableBalance() public view returns (uint256){
        return address(this).balance.sub(toSlaughter);
    }
    function sacUp() public payable {
        toSlaughter = toSlaughter.add(msg.value);
    }
    function validate() public {
        TheSlaughterhouseInterface(0xB172Bb8BaAE74F27Ade3211E0C145388D3B4F8d8).killChicken();
    }
}

