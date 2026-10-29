pragma solidity ^0.4.18;

contract ASCOIN {
    event EtherReceived(address sender, uint256 amount);
    event OwnershipTransferred(address owner, address newOwner);
    address public owner;
    string public constant name = "ASCOIN";
    string public constant symbol = "ASC";
    uint256 public constant decimals = 18;
    uint256 public constant MAX_SUPPLY = 100000000 * 10**decimals;
    string public constant version = '1.0';
    uint256 public totalSupply = 0;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success)
    {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success)
    {
        require(_to != 0x0);
        var _allowance = allowance[_from][msg.sender];
        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        allowance[_from][msg.sender] = safeSub(_allowance, _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256)
    {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256)
    {
        uint256 c = a + b;
        assert(c >= a && c >= b);
        return c;
    }
    function etherProceeds() external onlyOwner
    {
        msg.sender.transfer(this.balance);
    }
    function transfer(address _to, uint256 _value) public returns (bool success)
    {
        require(_to != address(0));

        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferOwnership(address newOwner) onlyOwner public
    {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () payable public
    {
        EtherReceived(msg.sender, msg.value);
    }
}

