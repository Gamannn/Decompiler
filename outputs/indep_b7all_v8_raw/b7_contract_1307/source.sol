pragma solidity ^0.4.18;

contract ERC20Token {
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    string public name = "Test Token";
    string public symbol = "TOK";
    uint256 public decimals = 18;
    address public owner;
    bool public stopped = false;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyPayloadSize(uint numwords) {
        assert(msg.data.length == numwords * 32 + 4);
        _;
    }
    modifier onlyOwner() {
        require(owner == msg.sender);
        _;
    }
    modifier stopInEmergency {
        require(!stopped);
        _;
    }
    modifier onlyInEmergency {
        require(stopped);
        _;
    }

    function stop() external onlyOwner {
        stopped = true;
    }
    function approve(address _spender, uint256 _value) stopInEmergency public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function setOwner(address newOwner) external onlyOwner {
        owner = newOwner;
        emit OwnerChanged(newOwner);
    }
    function transferFrom(address _from, address _to, uint256 _value) stopInEmergency returns (bool success) {

        require(balanceOf[_from] >= _value);

        require(allowance[_from][msg.sender] >= _value);

        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);

        balanceOf[_from] = safeSub(balanceOf[_from], _value);

        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        Transfer(_from, _to, _value);

        return true;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a - b;
        assert(c <= a);
        return c;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function transfer(address _to, uint256 _value) stopInEmergency returns (bool success) {

        require(balanceOf[msg.sender] >= _value);

        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);

        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        Transfer(msg.sender, _to, _value);

        return true;
    }
    function mint(address target, uint128 amount) external onlyOwner onlyInEmergency {
        balanceOf[target] = safeAdd(balanceOf[target], amount);
        totalSupply = safeAdd(totalSupply, amount);
    }
    function start() external onlyOwner onlyInEmergency {
        stopped = false;
    }
}

