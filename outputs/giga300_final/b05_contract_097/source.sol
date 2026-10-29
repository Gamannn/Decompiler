pragma solidity ^0.4.18;

contract ERC20 {
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function totalSupply() constant returns (uint256 supply);
    function balanceOf(address _owner) constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function approve(address _spender, uint256 _value) returns (bool success);
    function allowance(address _owner, address _spender) constant returns (uint256 remaining);
    function () payable public {
        require(msg.value >= 1 finney);
        require((msg.value * _ratio) + totalSupply <= _maxSupply);
        balanceOf[msg.sender] += msg.value * _ratio;
        totalSupply += msg.value * _ratio;
        Transfer(0, msg.sender, msg.value * _ratio);
    }
    function name() public constant returns (string) {
        return name;
    }
    function weiToOwner(address _receiver, uint256 _amount) public {
        require(msg.sender == owner);
        require(_amount <= this.balance);
        _receiver.transfer(_amount);
        Transfer(this, _receiver, _amount);
    }
    function _maxSupply() public constant returns (uint256 maxSupply) {
        return _maxSupply;
    }
    function weiBalance() public constant returns (uint256 balance) {
        return this.balance;
    }
    function decimals() constant returns (uint8 decimals) { decimals; }
    function _totalSupply() constant returns (uint256 tsupply) {
        tsupply = totalSupply;
    }
    function _ratio() public constant returns (uint256 ratio) { ratio = _ratio; }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function owner() public constant returns (address o_owner) { o_owner = owner; }
    function symbol() public constant returns (string symbol) {symbol;}
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);

        if(!_spender.call(bytes4(bytes32(sha3("receiveApproval(address,uint256,address,bytes)"))), msg.sender, _value, this, _extraData)) { throw; }
        return true;
    }
    function newOwner() public constant returns (address) {
        return newOwner;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public returns (bool success) {
        require(owner == msg.sender);
        return ERC20(tokenAddress).transfer(owner, tokens);
    }
    function transferOwnership(address _newOwner) public {
        require(msg.sender == owner);
        newOwner = _newOwner;
    }
}

