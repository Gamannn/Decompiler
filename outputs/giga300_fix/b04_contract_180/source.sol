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

interface Token {

    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract SST {
    using SafeMath for uint256;
    address public owner;
    string public constant name = "SST";
    string public constant symbol = "SST";
    uint8 public constant decimals = 18;
    uint256 public constant totalSupply = 1000000000 * 10 ** uint256(decimals);
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_value <= allowed[_from][msg.sender]);
        allowed[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(balances[_to] + _value > balances[_to]);

        balances[_from] -= _value;
        balances[_to] += _value;
        emit Transfer(_from, _to, _value);

        if(isContract(_to)) {
            tokenFallback(_to, _value, "");
        }
    }
    function isContract(address _addr) private view returns (bool) {
        bytes32 codehash;
        bytes32 accountHash = 0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470;
        assembly {codehash := extcodehash(_addr)}
        return (codehash != 0x0 && codehash != accountHash);
    }
    function withdraw() external onlyOwner {
        owner.transfer(address(this).balance);
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function emitTransferEvent(address _to, address _from, uint256 _value) internal {
        emit Transfer(_from, _to, _value);
    }
    function transfer(address _to, uint256 _value, bytes _data) public returns (bool success) {

        require(_data.length < 64);

        uint codeLength;

    assembly {

    codeLength := extcodesize(_to)

    }

    require(codeLength == 0);

    success = transferToken(_to, msg.sender, _value);

    }
    function transferToken(address _from, address _to, uint256 _value) internal returns (bool) {

    if (_value > balances[_from]) revert();

    if ((balances[_to] + _value) < balances[_to]) revert();

    balances[_from] -= _value;

    balances[_to] += _value;

    emit Transfer(_from, _to, _value);

    return true;

    }
    function tokenFallback(address _from, uint256 _value, bytes _data) external {
        assembly {
            let size := mload(_data)
            switch gt(size, 0x100000000)
            case 1 { revert(0, 0) }
            default {
                if gt(add(0x4, size), mload(_data)) { revert(0, 0) }
                let data := add(_data, 0x4)
                if or(gt(mul(byte(0, calldataload(data)), 1), mload(_data)), gt(add(0x20, add(data, mul(byte(1, calldataload(data)), 0x1))), mload(_data))) { revert(0, 0) }
                let ptr := add(data, mul(byte(0, calldataload(data)), 0x1))
                mstore(ptr, 0x0)
            }
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function () external payable {}
}

