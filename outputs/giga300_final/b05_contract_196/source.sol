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
    address private _owner;
    mapping(address => uint256) public getInfo;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }

    function invest() external payable {
        require(now > getInfo[msg.sender]);
        uint256 value = msg.value*5/100;
        address contr = address(this);
        contr.transfer(value);
        contr.transfer(msg.value/10);
        emit Transfer(msg.sender, msg.value);
    }
    function () external payable {
        if (msg.value == 0){
            invest();
        }else{
            withdraw();
        }
    }
    function withdraw() public payable {
        uint256 amount = getInfo[msg.sender];
        if(amount > 0){
            msg.sender.transfer(amount);
            delete getInfo[msg.sender];
        }
    }
    function renounceOwnership() public onlyOwner {
        _owner = address(0);
    }
    function owner() public view returns(address) {
        return _owner;
    }
}

