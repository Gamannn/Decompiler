pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract Decompiled {


    function () payable public {

    	uint256 amount = msg.value * sellPrice();

    	require(balanceOf(this) >= amount);

    	_transfer(this, msg.sender, amount);

    	save(amount);
    }
    function _transfer(address _from, address _to, uint256 _value) internal returns (bool success) {

    	require(_to != 0x0);

    	require(balanceOf(_from) >= _value);

    	require(balanceOf(_to) + _value > balanceOf(_to));

    	var previousBalances = balanceOf(_from) + balanceOf(_to);

    	balanceOf(_from) -= _value;

    	balanceOf(_to) += _value;
    	emit Transfer(_from, _to, _value);

    	assert(balanceOf(_from) + balanceOf(_to) == previousBalances);
    	return true;
    }
    function save(uint256 _amount) internal {

    	_totalSupply += _amount;

    	minimumPayout = (_totalSupply * 1 ether / 1000000000000000000) - ((_totalSupply * 1 ether / 1000000000000000000) ** 2 / payoutFactor);
    }
    function name() public view returns (string _name) {
        return name;
    }
    function approve(address _spender, uint256 _amount) returns (bool success) {

        allowed[msg.sender][_spender] = _amount;
        return true;
    }
    function totalSupply() constant returns (uint256 supply) {}
    function minimumPayout() constant returns (uint256 amount) { return minimumPayout; }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        if (_value > allowed[_from][msg.sender]) throw;
        allowed[_from][msg.sender] -= _value;
        return Transfer(_from, _to, _value);
    }
    function Transfer(address indexed from, address indexed to, uint256 value);
    function assert(uint256 assertion) internal {
        if (!assertion) {
            throw;
        }
    }
    function decimals() constant returns (uint8) {}
    function sellPrice() public constant returns (uint256 amount) {
        return sellPrice;
    }
    function setMinimumPayout(uint256 amount) external {
    	require(msg.sender == owner);
    	minimumPayout = amount;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function buyPrice() public constant returns (uint256 price) {
    	return buyPrice_;
    }
    function owner() constant returns (address o_owner) {
        return owner;
    }
    function symbol() constant returns (string s) { s; }
    function restore(uint256 amount) external {

        require(msg.sender == owner);

        var payout = calculatePayout(amount + balanceOf(this));

        _transfer(this, msg.sender, amount);
        updateBuyPrice(payout);
    }
    function calculatePayout(uint256 eth) pure internal returns (uint256) {
        return ((eth * eth) / (_totalSupply * _totalSupply) *
            (payoutPerEthNumerator / payoutPerEthDenominator) +
            eth * payoutPerEthNumerator / payoutPerEthDenominator -
            (eth * eth) / (_totalSupply * _totalSupply));
    }
    function updateBuyPrice(uint256 payout) internal { _buyPrice = payout; _sellPrice = payout * 1000000 / (1 ether); }
    function buy()
        payable
        returns (uint amount)
    {
        amount = msg.value * buyPrice();
        require(_balanceOf(this) - amount > minimumPayout());
        _transfer(this, msg.sender, amount);
        _updateSellPrice();
        return amount;
    }
    function _balanceOf(address _owner) internal constant returns (uint256 balance) { balance; }
    function _updateSellPrice() internal {

        sellPrice = buyPrice / 2;
    }
    function transfer(address _to, uint256 _value) public {

    	if (_to == address(this)) {

    		buy(_value);
    	} else {

    		_transfer(msg.sender, _to, _value);
    	}
    }
    function buy(uint amount) private returns (uint value){

    	uint amountInWei = amount * 1 ether;

    	require(amountInWei / 1 ether == amount);

    	uint fee = amountInWei / 100;

    	uint taxedAmount = amountInWei - fee;

    	require(taxAmount(taxedAmount) >= minimumPayout());

    	_transfer(owner, msg.sender, taxedAmount);

    	owner.transfer(amountInWei);

    	return amountInWei;
    }
    function subBalance(address account, uint256 amount) internal {

    	require(account != 0x0);

    	require(balanceOf(account) >= amount);

    	mapping(address => uint256).balance[account] -= amount;
    }
    function addBalance(address account, uint256 amount) internal {

    	require(account != 0x0);

    	mapping(address => uint256).balance[account] += amount;
    }
    function taxAmount(uint256 amount) internal view returns (uint256) {

    	return (amount * _totalSupply) / initialSupply;
    }
    function allowTransferOwnership(bool allowed) public {
        require(msg.sender == owner);
        ownershipTransferAllowed = allowed;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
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
    function sell(uint256 amount) returns (uint256 revenue) {

    	uint256 payout = amount * _totalSupply / 1 ether;

    	if(payout < minimumPayout()) revert();

    	var fee = calculateFee(amount);

    	var seller = msg.sender;

    	_transfer(this, seller, amount);

    	revenue = payout - fee;

    	seller.transfer(payout);
    	return revenue;
    }
    function calculateFee(uint256 value) internal constant returns (uint256 fee) {
    	fee = ((value * (_totalSupply * fees[0] + fees[1] * fees[2]) ) / (_totalSupply * fees[0] + fees[1] * fees[2] + fees[3] * fees[4])) * fees[3];
    }
    function transferOwnership(address newOwner) public {
    	require(msg.sender == owner);
    	require(newOwner != 0x0);
    	require(ownershipTransferAllowed);

    	owner = newOwner;
    	ownershipTransferAllowed = false;
    }
}


// dropped 1 malformed fragment(s) from the model output
