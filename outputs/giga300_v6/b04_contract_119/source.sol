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

contract PresaleContract {
    using SafeMath for uint256;
    address public owner;
    bool public paused = false;
    mapping(address => uint256) public accountToBoughtNum;
    uint256 public totalSupplyForPresale;
    uint256 public accountBuyLimit;
    uint256 public remainPackage;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Pause();
    event Unpause();
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier whenNotPaused() {
        require(!paused);
        _;
    }
    modifier whenPaused() {
        require(paused);
        _;
    }
    event Buy(address indexed buyer);

    function pause() onlyOwner whenNotPaused public {
        paused = true;
        emit Pause();
    }
    function buyPresale() external payable whenNotPaused {
        address sender = msg.sender;
        require(accountToBoughtNum[sender] + 1 < accountBuyLimit);

        require(remainPackage > 0);

        uint256 weiAmount = msg.value;

        uint256 tokens = weiAmount.sub(0.001 ether).mul(1000000000000000000).div(10000).add(200000000000000000000000000);

        require(weiAmount >= tokens.add(0.001 ether));

        accountToBoughtNum[sender]++;
        remainPackage--;
        emit Buy(sender);
    }
    function withdrawETH() external onlyOwner {
        owner.transfer(this.balance);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function unpause() onlyOwner whenPaused public {
        paused = false;
        emit Unpause();
    }
}

