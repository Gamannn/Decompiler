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

contract Snip3rFarmerVault {
	function harvestAllFarmsFor(address _yoyodyne) public;
}

contract Snip3rFarmer {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSnipe;
    mapping (address => uint256) public sacUpto;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
    	require(msg.sender == owner);
    	_;
    }

    function fetchvault() public {
    	Snip3rFarmerVault(owner).harvestAllFarmsFor(this);
    }
    function unfetchedVault() public view returns (uint256) {
    	return Snip3rFarmerVault(owner).sacUpto(address(this));
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function () external payable {}
    function fetchBalance() external onlyOwner{
    	uint256 amount = address(this).balance.sub(toSnipe);
    	msg.sender.transfer(amount);
    }
    function harvestableBalance() public view returns(uint256){
    	return address(this).balance.sub(toSnipe);
    }
    function sacUp() external payable{
    	toSnipe = toSnipe.add(msg.value);
    }
}
