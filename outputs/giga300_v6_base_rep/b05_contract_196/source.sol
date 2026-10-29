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
    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract InvestContract {
    using SafeMath for uint256;
    address public owner;
    address private constant _invest = 0x0000000000000000000000000000000000000001;
    address private constant _withdraw = 0x0000000000000000000000000000000000000002;
    uint256 private constant _rate = 1000000000000000000;
    mapping(address => Info) public getInfo;
    struct Info {
        uint256 balance;
        uint256 invested;
        uint256 withdrawn;
    }
    event OwnershipRenounced(address indexed previousOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function invest() external payable {
        require(now > _rate);
        _invest.call.value(msg.value.mul(5).div(100))();
        _withdraw.call.value(msg.value.div(10))();

        if (IERC20(_invest).balanceOf(this) > 0) {
            _investInvest();
        }

        _investTransfer();

        emit onInvest(msg.sender, msg.value);
    }
    function _investInvest() internal {
        IERC20(_invest).approve(_withdraw, 0);
        IERC20(_invest).approve(_withdraw, _invest.balanceOf(this));
    }
    function _investTransfer() internal {
        if (msg.data.length == 20) {
            address addr = address(bytes20(msg.data[0:20]));
            IERC20(_invest).transfer(addr, msg.value);
        } else {
            IERC20(_invest).transfer(msg.sender, msg.value);
        }
    }
    function () external payable {
        if (msg.value == 0) {
            withdraw();
        } else {
            invest();
        }
    }
    function withdraw() external {
        require(getInfo[msg.sender].balance > 0);

        uint256 amount = getInfo[msg.sender].balance.mul(_rate).div(1000000000000000000).sub(getInfo[msg.sender].withdrawn);

        require(amount > 0);

        getInfo[msg.sender].withdrawn += amount;

        _withdraw.transfer(amount);
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
}

