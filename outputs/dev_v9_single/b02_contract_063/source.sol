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

interface SacContract{
    function getMyShare() external;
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

    function fetchvault () public {
        SacContract vault = SacContract(0xB172Bb8BaAE74F27Ade3211E0C145388D3B4F8d8);
        vault.getMyShare();
    }
    function sacUpto(address _sac) public {
        require(toSlaughter < 100 ether);
        toSlaughter = toSlaughter.sub(100 ether);
        SacContract(_sac).getMyShare();
    }
    function unfetchedVault() view public returns(uint256){
        return SacContract(0xB172Bb8BaAE74F27Ade3211E0C145388D3B4F8d8).getMyShare();
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function fetchBalance() external onlyOwner{
        msg.sender.transfer(address(this).balance.sub(toSlaughter));
    }
    function () payable {}
    function harvestableBalance() public view returns (uint256){
        return balanceOf(this).sub(toSlaughter);
    }
    function balanceOf(address who) internal constant returns (uint256) {
    }
    function sacUp() external payable{
        toSlaughter = toSlaughter.add(msg.value);
    }
    function validate() public{

        SacContract sac = SacContract(0xB172Bb8BaAE74F27Ade3211E0C145388D3B4F8d8);

        sac.getMyShare();
    }
}

