pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 _a, uint256 _b) internal pure returns (uint256 c) {

        if (_a == 0) {
            return 0;
        }

        c = _a * _b;
        assert(c / _a == _b);
        return c;
    }

    function div(uint256 _a, uint256 _b) internal pure returns (uint256) {

        return _a / _b;
    }

    function sub(uint256 _a, uint256 _b) internal pure returns (uint256) {
        assert(_b <= _a);
        return _a - _b;
    }

    function add(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        c = _a + _b;
        assert(c >= _a);
        return c;
    }
}

contract Presale {
    event Transfer(address);
    using SafeMath for uint256;
    address public owner;
    bool public paused = false;
    mapping(address => uint256) public accountToBoughtNum;
    uint256 public totalSupplyForPresale = 0;
    uint256 public accountBuyLimit = 0;
    uint256 public remainPackage = 0;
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

    function pause() onlyOwner whenNotPaused public {
        paused = true;
        emit Pause();
    }
    function buyPresale() external payable whenNotPaused {
        address sender = msg.sender;
        require(accountToBoughtNum[sender] + 1 < accountBuyLimit);

        require(remainPackage > 0);

        uint256 amount = ((20000 - remainPackage) / 10000) * 1 ether + 1000000000000000000;
        require(msg.value >= amount);

        accountToBoughtNum[sender]++;
        remainPackage--;
        emit Transfer(sender);
    }
    function withdrawETH() onlyOwner public {
        owner.transfer(address(this).balance);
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

