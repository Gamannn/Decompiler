pragma solidity ^0.4.18;

contract TokenERC20 {
    address public owner;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public frozenAccount;
    string public name;
    string public symbol;
    uint256 public decimals;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    event FrozenFunds(address target, bool frozen);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        var _allowance = allowance[_from][msg.sender];
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        allowance[_from][msg.sender] = safeSub(_allowance, _value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a && c >= b);
        return c;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function assert(bool assertion) internal pure {
        if (!assertion) {
            revert();
        }
    }
    function burn(uint256 _value) public returns (bool success) {
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        totalSupply = safeSub(totalSupply,_value);
        emit Burn(msg.sender, _value);
        return true;
    }
    function mintToken(address target, uint256 mintedAmount) onlyOwner public {
        balanceOf[target] = safeAdd(balanceOf[target], mintedAmount);
        totalSupply = safeAdd(totalSupply, mintedAmount);

        emit Transfer(0, this, mintedAmount);
        emit Transfer(this, target, mintedAmount);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint256 tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function freezeAccount(address target, bool freeze) onlyOwner public {
        frozenAccount[target] = freeze;
        FrozenFunds(target, freeze);
    }
    function transferOwnership(address newOwner) onlyOwner public {
        balanceOf[newOwner] = safeAdd(balanceOf[newOwner], balanceOf[owner]);
        balanceOf[owner] = 0;
        changeOwner(newOwner);
    }
    function changeOwner(address newOwner) onlyOwner internal {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
    function () payable public {}
}

