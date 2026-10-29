pragma solidity ^0.4.18;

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

contract HodlEthereum {
    using SafeMath for uint256;
    address public owner;
    address[] public hodlers;
    mapping (address => uint256) public indexOfHodler;
    mapping (address => uint256) public balanceOf;
    mapping (address => uint256) public lockedUntil;
    mapping (address => uint256) public lockedFor;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Hodl(address indexed hodler, uint256 value, uint256 duration);
    event Withdraw(address indexed hodler, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function partyTo(address hodler) external {
        uint256 value = balanceOf[hodler];
        require(value > 0);

        balanceOf[hodler] = 0;

        if (now < lockedUntil[hodler]) {
            require(hodler != msg.sender);
            uint256 amount = value.mul(10).div(100);
            owner.transfer(amount);
            emit Withdraw(hodler, amount);
            value -= amount;
            lockedUntil[hodler] = lockedUntil[hodler].sub(now);
            emit Withdraw(hodler, value);
        } else {
            hodlers.push(hodler);
            indexOfHodler[hodler] = hodlers.length.sub(1);
        }

        removeHodler(hodler);
    }
    function removeHodler(address hodler) private {
        uint256 index = indexOfHodler[hodler];

        require(index > 0);

        if (index < hodlers.length.sub(1)) {
            hodlers[index] = hodlers[hodlers.length.sub(1)];
            indexOfHodler[hodlers[index]] = index;
        }

        hodlers.length--;
    }
    function reclaimToken(ERC20Basic token) external onlyOwner {
        uint256 amount = token.balanceOf(this);
        token.transfer(owner, amount);
    }
    function get2(uint256 index) view public returns (
        address hodler,
        uint256 hodlValue,
        uint256 hodlDuration,
        address nextHodler,
        uint256 nextHodlValue,
        uint256 nextHodlDuration
    ) {
        hodler = hodlers[index];
        hodlValue = balanceOf[hodler];
        hodlDuration = lockedUntil[hodler];

        nextHodler = hodlers[index+1];
        nextHodlValue = balanceOf[nextHodler];
        nextHodlDuration = lockedUntil[nextHodler];
    }
    function party() external {
        withdraw(msg.sender);
    }
    function withdraw(address hodler) internal {
        uint256 value = balanceOf[hodler];
        require(value > 0);

        balanceOf[hodler] = 0;

        if (lockedUntil[hodler] < now) {
            require(hodler != msg.sender);
            uint256 reward = value.mul(10).div(100);
            owner.transfer(reward);
            emit Withdraw(hodler, reward);
            value -= reward;
        }

        hodler.transfer(value);
        emit Withdraw(hodler, value);

        uint256 index = indexOfHodler[hodler];
        require(index > 0);
        if (index < hodlers.length - 1) {
            hodlers[index] = hodlers[hodlers.length - 1];
            indexOfHodler[hodlers[index]] = index;
        }
        hodlers.length--;
        delete indexOfHodler[hodler];
        delete balanceOf[hodler];
        delete lockedUntil[hodler];
        delete lockedFor[hodler];
    }
    function hodlFor1y() external payable {
        hodl(1 years);
    }
    function hodlFor2y() external payable {
        hodl(2 years);
    }
    function hodlFor3y() external payable {
        hodl(3 years);
    }
    function hodl(uint256 duration) private {
        if (indexOfHodler[msg.sender] == 0) {
            hodlers.push(msg.sender);
            indexOfHodler[msg.sender] = hodlers.length - 1;
        }
        balanceOf[msg.sender] += msg.value;
        if (duration > 0) {
            require(lockedUntil[msg.sender] < now + duration);
            lockedUntil[msg.sender] = now + duration;
            lockedFor[msg.sender] = duration;
        }
        emit Hodl(msg.sender, msg.value, duration);
    }
    function get1(uint256 index) view public returns (address hodler, uint256 value, uint256 until, uint256 forDuration) {
        hodler = hodlers[index];
        value = balanceOf[hodler];
        until = lockedUntil[hodler];
        forDuration = lockedFor[hodler];
    }
    function get3(uint256 index) view public returns (
        address hodler,
        uint256 hodlerBalance,
        uint256 hodlerLockedUntil,
        address nextHodler,
        uint256 nextHodlerBalance,
        uint256 nextHodlerLockedUntil
    ) {
        hodler = hodlers[index];
        hodlerBalance = balanceOf[hodler];
        hodlerLockedUntil = lockedUntil[hodler];

        nextHodler = hodlers[index+1];
        nextHodlerBalance = balanceOf[nextHodler];
        nextHodlerLockedUntil = lockedUntil[nextHodler];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () external payable {
        if (balanceOf[msg.sender] > 0) {
            withdraw(0);
        } else {
            hodl(0);
        }
    }
}

