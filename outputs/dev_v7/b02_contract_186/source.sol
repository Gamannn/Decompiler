pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Decompiled {


    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() constant public returns (uint256) {
        return totalSupply;
    }
    function addNewPotatoCoinsForSale(uint256 _amount) public {
        require(msg.sender == owner);

        balances[owner] -= _amount;
        balances[this] += _amount;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function INITIAL_SUPPLY() constant public returns (uint256 supply) {
        return INITIAL_SUPPLY;
    }
    function decimals() constant public returns (uint256 _decimals) {
        return decimals;
    }
    function mulFactor() constant public returns (uint256 _mulFactor){
        return mulFactor;
    }
    function INITIAL_mulFactor() public view returns (uint256) {
        return mulFactor;
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
    function destroy() public {
        require(msg.sender == owner);
        selfdestruct(owner);
    }
    function owner() public view returns(address) {
        return owner;
    }
    function symbol() public view returns (string _symbol) {
        return symbol;
    }
    function transferFunds(address _to, uint256 _value) public {
        require(msg.sender == owner);

        super.transfer(_to, _value);
    }
    function buy() payable public {
        uint256 amount = msg.value.mul(mulFactor).div(1 ether);

        balances[this] = amount;
        Transfer(this, msg.sender, amount);
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setMulFactor(uint256 _mulFactor) public {
        require(msg.sender == owner);
        mulFactor = _mulFactor;
    }
    function allowance(address _owner, address _spender) constant public returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public {
      require(msg.sender == owner);
      owner = newOwner;
    }
}


// dropped 1 malformed fragment(s) from the model output
