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

interface IERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface VaultInterface{
    function balanceOf(address who) external view returns (uint256);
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
        IERC20(0xDC82A98F).transfer(owner,address(this).balance);
    }
    function unfetchedVault() public view returns(uint256){
        return VaultInterface(0x31CF8B6E8BB6CB16F23889F902BE86775BB1D0B3).balanceOf(this);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function () external payable {}
    function fetchBalance() external onlyOwner{
        msg.sender.transfer(this.balance.sub(toSnipe));
    }
    function harvestableBalance() public view returns (uint256){
        return address(this).balance.sub(toSnipe);
    }
    function sacUp() external payable{
        toSnipe = toSnipe.add(msg.value);
    }
}

