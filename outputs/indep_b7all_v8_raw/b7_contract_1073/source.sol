pragma solidity ^0.4.18;

contract TokenERC20 {
    address public owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => uint256) public lock;
    mapping (address => bool) public freezeIn;
    mapping (address => bool) public freezeOut;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {}
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(_value != 0 || allowance[msg.sender][_spender] == 0);

        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value < allowance[_from][msg.sender]);
        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);
        _transfer(_from, _to, _value);
        return true;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(_to != 0x0);

        require(balanceOf[_from] >= _value);

        require(now >= lock[_from]);

        require(!freezeIn[_from]);

        require(!freezeOut[_to]);

        balanceOf[_from] = safeSub(balanceOf[_from], _value);

        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        emit Transfer(_from, _to, _value);
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function withdrawEther(uint amount) onlyOwner public {
        owner.transfer(amount);
    }
    function setLock(address[] addrs, uint256[] values) onlyOwner public {
        require(addrs.length == values.length);

        for (uint i = 0; i < addrs.length; i++) {
            lock[addrs[i]] = values[i];
        }
    }
    function setFreezeOut(address[] addrs, bool flag) onlyOwner public {
        for (uint i = 0; i < addrs.length; i++) {
            freezeOut[addrs[i]] = flag;
        }

        emit FreezeOutEvent(addrs, flag);
    }
    function burn(uint256 _value) public {
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        totalSupply = safeSub(totalSupply,_value);
        Burn(msg.sender, _value);
    }
    function setNameSymbol(string newName, string newSymbol) onlyOwner public {
        name = newName;
        symbol = newSymbol;
    }
    function mint(uint256 _mintedAmount) onlyOwner public {
        balanceOf[owner] = safeAdd(balanceOf[owner], _mintedAmount);
        totalSupply = safeAdd(totalSupply, _mintedAmount);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function setFreezeIn(address[] addrs, bool f) onlyOwner public {
        for (uint i = 0; i < addrs.length; i++) {
            freezeIn[addrs[i]] = f;
        }
        emit FreezeInEvent(addrs, f);
    }
    function FreezeInEvent(address[] addrs, bool f);
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
    }
}

