pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract Decompiled {


    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function pushToApproved(address _addr, uint8 _wave) public returns (bool success) {
        require(msg.sender == owner);
        approved[_addr] = _wave;
        return true;
    }
    function totalSupply() constant returns (uint256 supply) {}
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        balances[_from] = SafeMath.safeSub(balances[_from], _value);
        allowed[_from][msg.sender] = SafeMath.safeSub(allowed[_from][msg.sender], _value);
        balances[_to] = SafeMath.safeAdd(balances[_to], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function burnTokens(uint256 _value) returns (bool success) {
        require(balances[msg.sender] > _value);
        balances[msg.sender] -= _value;
        _totalSupply -= _value;
        Transfer(msg.sender, 0x0, _value);
        return true;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function setPrices(uint256 _firstWavePrice, uint256 _secondWavePrice, uint256 _thirdWavePrice) public returns (bool success) {
        require(msg.sender == owner);
        firstWavePrice = _firstWavePrice;
        secondWavePrice = _secondWavePrice;
        thirdWavePrice = _thirdWavePrice;
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

        balances[msg.sender] = safeSub(balances[msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setPreSaleContract(address _preSaleContract) public returns (bool success) {
        require(msg.sender == owner);
        preSaleContract = _preSaleContract;
        return true;
    }
    function updateSaleStatus() public returns(bool success){
        require(owner == msg.sender);
        saleOngoing = true;
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    public
    returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public {
        require(msg.sender == owner);
        newOwner = _newOwner;
    }
}

// dropped 3 malformed fragment(s) from the model output
