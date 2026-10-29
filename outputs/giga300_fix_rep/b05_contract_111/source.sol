pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract BitexToken {
    address public owner;
    address public newOwner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public _totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyPayloadSize(uint size) {
        if(msg.data.length < size + 4) {
            revert();
        }
        _;
    }
    modifier onlyPayloadSize(uint size) {
        if(msg.data.length < size + 4) {
            revert();
        }
        _;
    }
    modifier onlyPayloadSize(uint size) {
        if(msg.data.length < size + 4) {
            revert();
        }
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() constant returns (uint256 supply) {}
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        balances[_from] = safeSub(balances[_from], _value);
        allowed[_from][msg.sender] = safeSub(allowed[_from][msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function withdrawTokens(address _tokenContract) public {
        require(msg.sender == owner);

        ERC20 token = ERC20(_tokenContract);
        uint256 amount = token.balanceOf(this);
        token.transfer(owner, amount);
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function withdrawEther() public {
        require(msg.sender == owner);
        owner.transfer(this.balance);
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function safeSub(uint256 a, uint256 b) public pure returns (uint256 c) {
        assert(b <= a);
        c = a - b;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        balances[msg.sender] = safeSub(balances[msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function safeDiv(uint a, uint b) public pure returns (uint c) {
        require(b > 0);
        c = a / b;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    public
    returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        spender.receiveApproval(msg.sender, _value, this, _extraData);
        return true;
    }
    function safeMul(uint a, uint b) public pure returns (uint c) {
        c = a * b;
        require(a == 0 || c / a == b);
    }
    function transferAnyERC20Token(address tokenAddress, uint256 tokens) public returns (bool success) {
        require(owner == msg.sender);
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function safeAdd(uint256 a, uint256 b) public pure returns (uint256 c) {
        c = a + b;
        require(c >= a);
    }
    function transferOwnership(address _newOwner) public {
        require(msg.sender == owner);
        newOwner = _newOwner;
    }
}

