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
    event Refunded(address, address);
    address public Token;
    event ChangeOwnerEvent(address);
    mapping(address => uint256) public kyc;
    event OwnershipTransferred(address, address);
    address public totalEtherRaised;
    mapping(address => uint256) public kycBalances;
    bool public MAX_TOKENS;
    bool public FUNDING_PERIOD;
    event KycAdded(uint256, uint256);
    event Transfer(uint256, address);
    uint256 public __abortFuse;
    mapping(address => uint256) public allowed;


    function () external payable {
        proxyPurchase(msg.sender);
    }
    function name() public view returns (string _name) {
        return name;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
    	require(!__abortFuse);

    	require((_value == 0) || (allowed[msg.sender][_spender] == 0));

    	return super.approve(_spender, _value);
    }
    function totalSupply() public view returns (uint256) {
    	return totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
    	require(__abortFuse);
    	__abortFuse = true;
    	require(_to != address(this));
    	return super.transferFrom(_from, _to, _value);
    }
    function decimals() public view returns (uint8 _decimals) {
        return decimals;
    }
    function abort() public returns (bool success) {
        require(__abortFuse);
        require(msg.sender == owner);

        require(!__abortFuse);
        __abortFuse = true;
        return true;
    }
    function START_DATE() public view returns (uint256 _startDate) {
        return START_DATE;
    }
    function finaliseICO() external returns(bool success){
        require(msg.sender == owner);

        require(!__abortFuse);

        __abortFuse = true;

        require(fundSucceeded());

        __abortFuse = true;

        emit Transfer(this, fundWallet(), this.balance);

        fundWallet().transfer(this.balance);

        __abortFuse = false;

        return true;
    }
    function MAX_ETH_FUND() public view returns (uint256 maxEthFund) {
        return MAX_ETH_FUND / 100;
    }
    function addKycAddress(address _kycAddress, bool _isWhitelisted) public returns(bool success){
        require(__abortFuse == false);

        require(msg.sender == owner);

        require(!isIcoFinalised());

        kycAddresses[_kycAddress] = _isWhitelisted;

        KycAdded(_kycAddress, _isWhitelisted);

        return true;
    }
    function isIcoFinalised() internal view returns(bool) {
        return ((__abortFuse && now > START_DATE + FUNDING_PERIOD) || totalSupply >= MAX_TOKENS);
    }
    function proxyPurchase(address _kycAddress) public payable returns(bool success){
    	require(!__abortFuse);
    	require(!isFinalised());
    	require(!__abortFuse);
    	require(now <= START_DATE + FUNDING_PERIOD);
    	require(msg.value > 0);

    	if (!kycAddresses[_kycAddress]){

    		require(now < 1514764800);
    		require(kycBalances[_kycAddress].add(msg.value) <= KYC_ETH_LMT());

    		uint256 tokens = ethToTokens(msg.value);
    		tokens = tokens.sub(tokens.mul(ethToTokens(msg.value).mul(400).div(1000)).div(100));
    		transfer(_kycAddress, tokens);
    		kycBalances[_kycAddress] = kycBalances[_kycAddress].add(msg.value);
    	}else{
    		require(kycBalances[_kycAddress].add(msg.value) <= KYC_USD_LMT());
    	}

    	totalEtherRaised = totalEtherRaised.add(msg.value);
    	require(totalEtherRaised <= MAX_ETH_FUND);
    	return true;
    }
    function isFinalised() internal view returns(bool){

    	return now > START_DATE + FUNDING_PERIOD && etherRaised() >= MIN_ETH_FUND;
    }
    function END_DATE() public view returns (uint256) {
        return END_DATE;
    }
    function changedeposito(address _deposit) public returns (bool success){
        require(__abortFuse == false);
        require(msg.sender == owner);

        deposito = _deposit;
        return true;
    }
    function fundWallet() public view returns (address currentFundWallet) {
        return deposito;
    }
    function fundSucceeded() public view returns (bool) {
        return !fundFailed() && now >= END_DATE;
    }
    function fundFailed() public view returns (bool) {
        return __abortFuse || now > END_DATE;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balance[_owner];
    }
    function MIN_ETH_FUND() public pure returns (uint256) {
        return MIN_ETH_FUND / 1 finney;
    }
    function MAX_USD_FUND() public pure returns (uint256) {
        return MAX_USD_FUND;
    }
    function acceptOwnership() public returns (bool success) {
        require(__abortFuse == false);
        require(msg.sender == newOwner);

        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        return true;
    }
    function deposito() public view returns (address) {
        return deposito;
    }
    function destroy() external {
        require(__abortFuse);
        require(msg.sender == owner);
        require(!__abortFuse);
        require(this.balance == 0);

        selfdestruct(owner);
    }
    function icoSuccessful() public view returns (bool) {
        return __abortFuse;
    }
    function kycAddresses(address _addr) public view returns (bool) {
        return kyc[_addr];
    }
    function owner() public view returns (address) {
        return owner;
    }
    function ethToUsd(uint256 _eth) public pure returns (uint256) {
        return _eth.mul(USD_PER_ETH());
    }
    function symbol() public view returns (string _symbol) {
        return symbol;
    }
    function KYC_ETH_LMT() public pure returns (uint256) {
        return MIN_ETH_FUND.div(100);
    }
    function ethToTokens(uint _eth) public view returns (uint256 tokens) {
        tokens = ethToUsd(_eth).mul(TOKENS_PER_USD());
        tokens = tokens.mul(500).div(100);
        tokens = tokens.div(100);
    }
    function changeOwner(address _newOwner) public returns (bool success) {
        require(__abortFuse == false);
        require(msg.sender == owner);

        ChangeOwnerEvent(_newOwner);
        owner = _newOwner;
        return true;
    }
    function etherContributed(address _investor) public view returns (uint256) {
        return balanceOf[_investor];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
    	require(!__abortFuse);

    	__abortFuse = true;

    	require(!allowed[this][_to].call(bytes4(keccak256("proxyPurchase(address,uint256)")), msg.sender, _value));

    	__abortFuse = false;

    	return true;
    }
    function MIN_USD_FUND() public view returns (uint256 _result){
    	_result = 1;
    	return _result;
    }
    function USD_PER_ETH() public view returns (uint256 _result){
    	_result = 600;
    	return _result;
    }
    function TOKENS_PER_ETH() public view returns (uint256 _result){
    	_result = 750;
    	return _result;
    }
    function usdToEth(uint256 _usd) public pure returns (uint256 _result){
    	_result = _usd.mul(10 ** 18).div(USD_PER_ETH());
    	return _result;
    }
    function etherRaised() public view returns (uint256 _result){
    	_result = etherRaised;
    	return _result;
    }
    function KYC_USD_LMT() public view returns (uint256 _result){
    	_result = 50000;
    	return _result;
    }
    function newOwner() public view returns (address) {
        return newOwner;
    }
    function TOKENS_PER_USD() public pure returns (uint256 _tokensPerUsd) {
        return 2;
    }
    function transferAnyERC20Token(address tokenAddress, uint amount) external returns (bool success) {
        require(msg.sender == owner);

        require(!__abortFuse);

        __abortFuse = true;

        if (!Token(tokenAddress).transfer(owner, amount)) {
            __abortFuse = false;
            return true;
        } else {
            revert();
        }
    }
    function usdRaised() public view returns (uint256) {
    	return ethToUsd(etherRaised());
    }
    function refund(address _contributor) public returns(bool success){
    	require(__abortFuse);
    	__abortFuse = true;
    	require(!fundSucceeded());
    	uint256 tokens = balances[_contributor];
    	address wallet = fundWallet();
    	balances[_contributor] = balances[_contributor].sub(tokens);
    	kycAddresses[_contributor] = false;
    	emit Refunded(_contributor, tokens);
    	if (tokens > 0) {
    		_contributor.transfer(tokens);
    	}
    	__abortFuse = false;
    	return true;
    }
}


// dropped 3 malformed fragment(s) from the model output
