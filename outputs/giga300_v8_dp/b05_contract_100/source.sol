pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Decompiled {
    uint256;
    address;
    string;
    uint256;
    uint256;
    uint8;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    uint256;
    mapping(address => uint256);
    uint256;
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    mapping(address => mapping(address => uint256));


    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return supply;
    }
    function transferSale(address _to, uint256 _value, uint256 _usd_amount, uint256 _presale_period) public returns (bool success){
    	require(_to != address(0));
    	require(_value <= balances[msg.sender]);
    	balances[msg.sender] = balances[msg.sender].sub(_value);
    	balances[_to] = balances[_to].add(_value);

    	soldAmount_USD += _usd_amount;
    	return true;
    }
    function maxAmountPresale_USD() public view returns (uint256 amount_presale_usd) {
    	amount_presale_usd = maxAmountPresale_USD_;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
    	require(_to != address(0));
    	require(_value <= balances[_to]);
    	require(_value <= allowed[_from][msg.sender]);

    	balances[_to] = balances[_to].sub(_value);
    	balances[_from] = balances[_from].add(_value);
    	allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
    	emit Transfer(_from, _to, _value);
    	return true;
    }
    function decimals() external view returns (uint8 _decimals) {
        return decimals;
    }
    function start_sale() public view returns (uint256 _start_sale){
        return start_sale;
    }
    function burn(uint256 _value) external {
        require(_value <= balances[msg.sender]);
        address spender = msg.sender;
        balances[spender] = balances[spender].sub(_value);
        totalSupply_ = totalSupply_.sub(_value);
        emit Burn(spender, _value);
    }
    function Burn(address _from, uint256 _value) public payable{
    	require(_value > 0 && _value <= balances[_from]);

    	balances[_from] = balances[_from].sub(_value);

    	totalSupply_ = totalSupply_.sub(_value);

    	emit Transfer(_from, address(0), _value);
    }
    function depositContrac(uint256 amount) public payable returns(bool success){
    	transfer(this,amount);
    	this.transfer(amount);
    	return true;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function soldAmount_USD() public view returns (uint256) {
        return sold_amount_USD;
    }
    function symbol() external view returns (string _symbol) {
        return symbol;
    }
    function ETHBalance(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
    	require(_to != address(0));
    	require(_value <= balances[msg.sender]);

    	balances[msg.sender] = balances[msg.sender].sub(_value);
    	balances[_to] = balances[_to].add(_value);
    	emit Transfer(msg.sender, _to, _value);

    	return true;
    }
    function affiliateAddress() public view returns (address){
        return afiliate_address;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function presalePeriod() public view returns (uint256){
        return preSale_period;
    }
    function contract_owner_address() public view returns(address){
        return owner;
    }
    function refund(address _to) public returns(bool success) {
    	require(address(this).balance > 0);
    	uint256 token_balance = balances[_to];
    	uint256 eth_balance = balances_eth[_to];

    	require(now > sale_end_time + 1 years && soldAmount_USD() < maxAmountPresale_USD());
    	require(token_balance > 0);
    	require(eth_balance > 0);

    	balances[_to] = token_balance.sub(eth_balance);
    	balances_eth[owner] = balances_eth[owner].add(eth_balance);
    	balances_eth[_to] = 0;

    	_to.transfer(eth_balance);
    	return true;
    }
}


// dropped 1 malformed fragment(s) from the model output
