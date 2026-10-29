pragma solidity ^0.4.18;

contract Token {
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    string public name;
    string public symbol;
    uint256 public decimals;
    address public owner;
    bool public stopped;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    modifier onlyPayloadSize(uint size) {
        if(msg.data.length < size + 4) revert();
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier whenNotStopped() {
        require(!stopped);
        _;
    }
    modifier whenStopped() {
        require(stopped);
        _;
    }
    event OwnerChanged(address newOwner);

    function stop() external onlyOwner {
        stopped = true;
    }
    function approve(address _spender, uint256 _value) whenNotStopped returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setOwner(address newOwner) external onlyOwner {
        owner = newOwner;
        OwnerChanged(newOwner);
    }
    function transferFrom(address _from, address _to, uint256 _value) public whenNotStopped returns (bool success) {
        require(balanceOf[_from] >= _value);
        require(allowance[_from][msg.sender] >= _value);

        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);
        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function safeSub(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function safeAdd(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function transfer(address _to, uint256 _value) whenNotStopped returns (bool success) {
        assert(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function mint(address target, uint128 amount) external onlyOwner whenStopped {
        balanceOf[target] = safeAdd(balanceOf[target], amount);
        totalSupply = safeAdd(totalSupply, amount);
    }
    function start() external onlyOwner {
        stopped = false;
    }
}

