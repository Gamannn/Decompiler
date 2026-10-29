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


    function () payable external{
    	emit Deposit(msg.sender,msg.value);
    }
    function MintToken(uint256 _value) public payable {
    	require(msg.value==0);
    	_mint(_value);
    }
    function _mint(uint256 _value) internal {
    	require(Owner==msg.sender);
    	require(totalSupply+_value>=totalSupply);

    	totalSupply += _value;
    	balances[this] += _value;
    	emit Transfer(this, balances[this]);
    }
    function FoundationTransfer(address _to, uint256 _value, uint256 _fee) public payable{
    require(msg.sender==Owner);
    require(this.balance>=_value && this.balance>=_fee);

    if(_value>0){
    _transfer(this,_to,_value);
    emit Transfer(this,_to,_value);
    }
    if(_fee>0){
    	require(balanceOf[this] > _fee);
    	balanceOf[this] -= _fee;
    	balanceOf[_to] += _fee;
    	emit Transfer(this, _to, _fee);
    	}
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(_to != 0x0);

        require(balanceOf[_from] >= _value);

        require(balanceOf[_to] + _value > balanceOf[_to]);

        uint previousBalances = balanceOf[_from] + balanceOf[_to];

        balanceOf[_from] -= _value;

        balanceOf[_to] += _value;
        emit Transfer(_from, _to, _value);

        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(!IsLocked(msg.sender));
        require(!IsLocked(_from)&&!IsLocked(_to));
        require(IsTradeable());
        if (balances[_from] >= _value && allowed[_from][msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            emit Transfer(_from, _to, _value);
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            balances[_to] += _value;
            return true;
        } else {
            return false;
        }
    }
    function IsLocked(address _addr) view internal returns (bool) {
        return LockedAccounts[_addr];
    }
    function decimals() public view returns (uint8 _decimals) { _decimals = 18; }
    function LockAccount(address Account) external { require(msg.sender==Owner); Locked[Account]=true; }
    function BuyToken(address _to, uint256 _value, string _note) public payable{
    require(msg.sender==Owner);
    require(balanceOf[this] >= _value && balanceOf[_to]+_value > balanceOf[_to]);
    emit TokenPurchase(_to,_value,'0x60',_note);
    balanceOf[this]-=_value;
    balanceOf[_to]+=_value;
    emit Transfer(this, _to, _value);
    }
    function DestroyToken(uint256 _value) public {
        require(msg.sender==Owner);
        require(balanceOf[this] >= _value);

        totalSupply -= _value;
        balances[this] -= _value;
        emit Transfer(this, 0, _value);
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function TransferOwner(address newOwner) public {
        require(msg.sender==Owner);
        Owner = newOwner;
    }
    function SetTradeable(bool tradeable) public {
        require(msg.sender==Owner);
        Tradeable=tradeable;
    }
    function symbol() public view returns(string _symbol) {
        return symbol;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(!IsLocked(msg.sender));
        require(IsTradeable());
        if (balances[msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            emit Transfer(msg.sender, _to, _value);
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            return true;
        } else {
            return false;
        }
    }
    function UnlockAccount(address _toUnlock) public {
        require(msg.sender==Owner);
        LockedAccounts[_toUnlock] = false;
    }
    function IsOwner(address addr) view public returns (bool) {return Owner==addr;}
}


// dropped 1 malformed fragment(s) from the model output
