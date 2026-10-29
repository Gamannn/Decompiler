pragma solidity ^0.4.18;

library SafeERC20 {
    function safeTransfer(ERC20Basic token, address to, uint256 value) internal {
        assert(token.transfer(to, value));
    }

    function safeTransferFrom(
        ERC20 token,
        address from,
        address to,
        uint256 value
    )
        internal
    {
        assert(token.transferFrom(from, to, value));
    }

    function safeApprove(ERC20 token, address spender, uint256 value) internal {
        assert(token.approve(spender, value));
    }
}

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract HodlEthereum {
    using SafeERC20 for ERC20;
    using SafeMath for uint256;
    address public owner;
    address[] public hodlers;
    mapping (address => uint256) public indexOfHodler;
    mapping (address => uint256) public balanceOf;
    mapping (address => uint256) public lockedUntil;
    mapping (address => uint256) public lockedFor;
    uint256 constant public hodlFor1y = 1 years;
    uint256 constant public hodlFor2y = 2 years;
    uint256 constant public hodlFor3y = 3 years;
    string public party = "https://etherscan.io/address/0xc02aaa39b223fe8d0a0e5c4a39694aec0f5e72f3#tokenhistory";
    mapping (address => uint256) public partyTo;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Hodl(address indexed hodler, uint256 amount, uint256 duration);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function reclaimToken(ERC20Basic token) external onlyOwner {
        uint256 balance = token.balanceOf(this);
        token.safeTransfer(owner, balance);
    }
    function hodlersCount() public view returns (uint256) {
        return hodlers.length;
    }
    function get2(uint index) external view returns (
        address hodlerAddress,
        uint256 hodlerBalance,
        uint256 hodlerLockedUntil,
        uint256 hodlerLockedFor,
        address nextHodlerAddress,
        uint256 nextHodlerBalance,
        uint256 nextHodlerLockedUntil,
        uint256 nextHodlerLockedFor
    ) {
        hodlerAddress = hodlers[index];
        hodlerBalance = balanceOf[hodlerAddress];
        hodlerLockedUntil = lockedUntil[hodlerAddress];
        hodlerLockedFor = lockedFor[hodlerAddress];

        nextHodlerAddress = hodlers[index+1];
        nextHodlerBalance = balanceOf[nextHodlerAddress];
        nextHodlerLockedUntil = lockedUntil[nextHodlerAddress];
        nextHodlerLockedFor = lockedFor[nextHodlerAddress];
    }
    function get1(uint index) external view returns (
        address hodlerAddress,
        uint256 hodlerBalance,
        uint256 hodlerLockedUntil,
        uint256 hodlerLockedFor
    ) {
        hodlerAddress = hodlers[index];
        hodlerBalance = balanceOf[hodlerAddress];
        hodlerLockedUntil = lockedUntil[hodlerAddress];
        hodlerLockedFor = lockedFor[hodlerAddress];
    }
    function get3(uint256 index) external view returns (
        address hodler,
        uint256 balance,
        uint256 lockedUntil,
        uint256 lockedFor,
        address nextHodler,
        uint256 nextBalance,
        uint256 nextLockedUntil,
        uint256 nextLockedFor
    ) {
        hodler = hodlers[index];
        balance = balanceOf[hodler];
        lockedUntil = this.lockedUntil[hodler];
        lockedFor = this.lockedFor[hodler];

        nextHodler = hodlers[index+1];
        nextBalance = balanceOf[nextHodler];
        nextLockedUntil = this.lockedUntil[nextHodler];
        nextLockedFor = this.lockedFor[nextHodler];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () external payable {
    	if (balanceOf[msg.sender] > 0) {
    		get1(0);
    	} else {
    		hodlFor1y();
    	}
    }
}

