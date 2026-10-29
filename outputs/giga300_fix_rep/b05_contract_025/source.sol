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


    function approve(address _spender, uint256 _value) public {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
    }
    function totalSupply() public view returns (uint256 tsupply){
        tsupply = totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public onlyPayloadSize(3 * 32) returns (bool) {
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);
        require(_to != address(this));

        if (_to != address(this)) {
            balances[_from] -= _value;
            balances[this] += _value;
            allowed[_from][msg.sender] -= _value;
            Transfer(_from, this, _value);
        } else {
            require(_value <= Price);

            uint256 exch = _value.mul(totalSupply).div(balanceOf(address(this)));
            require(exch <= this.balance);

            Price = balanceOf(address(this)).sub(_value).mul(this.balance.sub(Price)).div(balanceOf(address(this)));

            Price = SafeMath.div(SafeMath.add(Price,exch),2);

            totalSupply = SafeMath.add(totalSupply,exch);
            Price = SafeMath.div(this.balance,totalSupply);

            Transfer(_from, this, _value);
            allowed[_from][msg.sender] -= _value;
        }

        if (balanceOf(address(this)) == totalSupply) {
            uint256 exch = this.balance.sub(Price);
            owner.transfer(exch);
            Price = 0;
            totalSupply = 0;
            Transfer(this, owner, balanceOf(this));
        }

        Transfer(_from, _to, _value);
        return true;
    }
    function decimals() public constant returns (uint8) {
        return decimals;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function owner() public view returns (address owner) {owner; }
    function symbol() public view returns(string) {
        return symbol;
    }
    function Price() public view returns (uint256){
        return Price;
    }
    function changeOwner(address _owner) external {
    	require(msg.sender == owner);
    	require(_owner != address(0));
    	newOwner = _owner;
    }
    function transfer(address _to, uint256 _value) public onlyPayloadSize(2 * 32) returns (bool success) {
        require(_value <= balances[msg.sender]);
        if (_to != address(this)) {
            require(_value + balances[_to] > balances[_to]);
        }
        balances[msg.sender] -= _value;
        balances[_to] += _value;
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function confirmOwner() public {
        require(msg.sender == newOwner);
        owner = newOwner;
        delete newOwner;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function () payable external{
        require(msg.value > 0);
        require(msg.value>=10 finney && msg.value<=1 ether);
        buyTokens(msg.sender,msg.value);
    }
    function buyTokens(address beneficiary, uint256 weiAmount) internal {
        uint256 tokens = weiAmount.div(Price);

        require(tokens>0);
        require(balances[beneficiary].add(tokens)>balances[beneficiary]);
        totalSupply += tokens;
        balances[beneficiary] += tokens;
        uint256 market_value=totalSupply.mul(Price).div(10);
        require(market_value>0);
        require(weiAmount%market_value==0);
        Transfer(this, beneficiary, tokens);
        owner.transfer(weiAmount.mul(5).div(100));
        this.transfer(weiAmount.mul(95).div(100));
    }
}


// dropped 1 malformed fragment(s) from the model output
