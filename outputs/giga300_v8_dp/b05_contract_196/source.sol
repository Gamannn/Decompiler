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

contract Invest {
    using SafeMath for uint256;
    address public owner;
    address private constant wallet1 = 0x0000000000000000000000000000000000000001;
    address private constant wallet2 = 0x0000000000000000000000000000000000000002;
    uint256 private constant rate = 1000;
    uint256 private constant minimalInvestment = 0.1 ether;
    mapping (address => Info) public getInfo;
    struct Info {
        uint256 invested;
        uint256 percent;
        uint256 atBlock;
    }
    event OwnershipRenounced(address indexed previousOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function invest() external payable {
        require(getInfo[msg.sender].atBlock <= block.number);

        wallet1.transfer(msg.value.mul(5).div(100));
        wallet2.transfer(msg.value.div(10));

        if (getInfo[msg.sender].percent > 0) {
            withdraw();
        }

        getInfo[msg.sender] = Info({
            invested: getInfo[msg.sender].invested.add(msg.value),
            percent: rate,
            atBlock: block.number
        });

        if (msg.data.length == 20) {
            setPercent(msg.sender, msg.value);
        }

        emit onInvest(msg.sender, msg.value);
    }
    function setPercent(address _sender, uint256 _value) private {
        getInfo[_sender].percent = _value.mul(100).div(_value.add(getInfo[_sender].invested));
    }
    function () external payable {
        if (msg.value == 0) {
            withdraw();
        } else {
            invest();
        }
    }
    function withdraw() public {
        require(getInfo[msg.sender].atBlock < block.number);

        uint256 amount = getInfo[msg.sender].invested.mul(getInfo[msg.sender].percent).div(rate);
        uint256 currentPercent = getInfo[msg.sender].percent;
        getInfo[msg.sender].percent = 0;
        wallet1.transfer(amount.div(2));
        wallet2.transfer(amount.sub(amount.div(2)));
        emit onWithdraw(msg.sender, amount, currentPercent);
    }
    function onWithdraw(address, uint256, uint256) public pure;
    function onInvest(address, uint256) public pure;
    function renounceOwnership() public onlyOwner {
        owner = address(0);
    }
}

