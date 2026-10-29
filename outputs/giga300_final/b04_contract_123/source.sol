pragma solidity ^0.4.18;

contract Decompiled {


    function approve(address _spender, uint _value) public returns (bool success) {
    	allowance[msg.sender][_spender] = _value;
    	Approval(msg.sender, _spender, _value);
    	return true;
    }
    function totalSupply() public constant returns (uint tsupply) {tsupply = sub(totalSupply, balanceOf[address(0)]);}
    function transferFrom(address _from, address _to, uint _value) public returns (bool success) {
        require(_value <= balanceOf[_from]);
        require(_value <= allowance[_from][msg.sender]);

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
    function decimals() public constant returns (uint8 decimals) { decimals; }
    function withdraw() public {
      require(msg.sender == owner);
      msg.sender.transfer(this.balance);
    }
    function balanceOf(address who) public constant returns (uint) {
        return balanceOf[who];
    }
    function acceptOwnership() public {
      require(msg.sender == newOwner);
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
      newOwner = address(0);
    }
    function owner() public constant returns (address o_owner) { o_owner = owner; }
    function symbol() public constant returns (string symbol) { symbol; }
    function transfer(address _to, uint _value) public returns (bool success) {
        require(_to != address(0));

        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        Transfer(msg.sender, _to, _value);
        return true;
    }
    function safeSub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function approveAndCall(address _spender, uint _value, bytes _extraData)
        public
        returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function newOwner() public constant returns (address) {
        return newOwner;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public returns (bool success) {
    if(msg.sender != owner) revert();
    return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function allowance(address _owner, address _spender) public constant returns (uint remaining) {
      return allowance[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public {
      require(msg.sender == owner);
      newOwner = _newOwner;
    }
    function () public payable {}
    function name() public constant returns (string) {
        return name;
    }
}


// dropped 1 malformed fragment(s) from the model output
