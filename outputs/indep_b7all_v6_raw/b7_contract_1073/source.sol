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

contract Token {
    using SafeMath for uint256;
    address public owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public lock;
    mapping(address => bool) public freezeIn;
    mapping(address => bool) public freezeOut;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Burn(address indexed burner, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {}
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require((_value == 0) || (allowance[msg.sender][_spender] == 0));

        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value < allowance[_from][msg.sender]);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {
        require(_to != 0x0);
        require(balanceOf[_from] >= _value);
        require(now >= lock[_from]);
        require(!freezeIn[_from]);
        require(!freezeOut[_to]);
        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function withdrawEther(uint256 amount) external onlyOwner {
        owner.transfer(amount);
    }
    function setLock(address[] _addrs, uint256[] _locks) external onlyOwner {
        require(_addrs.length == _locks.length);

        for (uint i = 0; i < _addrs.length; i++) {
            lock[_addrs[i]] = _locks[i];
        }
    }
    function setFreezeOut(address[] addresses, bool freeze) onlyOwner public {
        for (uint i = 0; i < addresses.length; i++) {
            freezeOut[addresses[i]] = freeze;
        }
        emit FreezeOutEvent(addresses, freeze);
    }
    function burn(uint256 _value) public {
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(msg.sender, _value);
    }
    function setNameSymbol(string _name, string _symbol) public onlyOwner {
        name = _name;
        symbol = _symbol;
    }
    function mint(uint256 _amount) onlyOwner public {
        balanceOf[owner] = balanceOf[owner].add(_amount);
        totalSupply = totalSupply.add(_amount);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function setFreezeIn(address[] _addrs, bool _freeze) public onlyOwner {
        for (uint i = 0; i < _addrs.length; i++) {
            freezeIn[_addrs[i]] = _freeze;
        }
        emit FreezeIn(_addrs, _freeze);
    }
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
    }
}

