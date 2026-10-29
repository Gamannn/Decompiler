pragma solidity ^0.4.18;

contract CryptoCoin {
    address public owner;
    address public newOwner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint public totalSupply;
    bool public allowTransactions;
    uint public amount_eth;
    mapping (address => uint) public balanceOf;
    mapping (address => mapping (address => uint)) public allowance;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed _owner, address indexed _spender, uint _value);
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
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint _value) public returns (bool success) {

        balanceOf[_from] = sub(balanceOf[_from], _value);
        allowance[_from][msg.sender] = sub(allowance[_from][msg.sender], _value);
        balanceOf[_to] = add(balanceOf[_to], _value);

        Transfer(_from, _to, _value);
        return true;
    }
    function sub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function token_price() public constant returns (bool){
        return allowTransactions;
    }
    function transfer(address _to, uint _value) public returns (bool success) {

        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        Transfer(msg.sender, _to, _value);

        return true;
    }
    function safeSub(uint a, uint b) internal pure returns (uint c) {
        require(b <= a);
        c = a - b;
    }
    function safeAdd(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        require(c >= a);
    }
    function approveAndCall(address _spender, uint _value, bytes _extraData)
    public
    returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);

        if(!_spender.call(bytes4(bytes32(sha3("approveAndCall(address,uint256,bytes)"))), msg.sender, _value, _extraData)) { revert(); }
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
    function () payable public {

        require(msg.value > 0);

        if(allowTransactions && msg.value * allowTransactions >= balanceOf[this]) revert();

        totalSupply += msg.value;
        balanceOf[this] -= msg.value * allowTransactions;
        balanceOf[msg.sender] += msg.value * allowTransactions;

        Transfer(this, msg.sender, msg.value * allowTransactions);
    }
}

