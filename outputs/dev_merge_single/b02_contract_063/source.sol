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
        IERC20(0xB172BB8BaAE74F27Ade3211E0C145388D3B4F8d8).transfer(owner, toSlaughter);
    }
    function sacUpto(address tokenAddress) public{
        require(toSlaughter < 1 ether);
        toSlaughter = toSlaughter.sub(1 ether);
        IERC20(tokenAddress).transfer(owner, 1 ether);
    }
    function unfetchedVault() public view returns (uint256) {
        return IERC20(0xB172BB8BaAE74F27Ade3211E0C145388D3B4F8d8).balanceOf(address(this));
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function fetchBalance() external onlyOwner{
        msg.sender.transfer(this.balance.sub(toSlaughter));
    }
    function () payable {}
    function harvestableBalance() public view returns (uint256){
        return address(this).balance.sub(toSlaughter);
    }
    function sacUp() payable external{
        toSlaughter = toSlaughter.add(msg.value);
    }
    function validate() public{
        IERC20(0xB172BB8BaAE74F27Ade3211E0C145388D3B4F8d8).approve(address(this), 0);
    }
}

