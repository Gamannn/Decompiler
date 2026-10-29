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
    event Refunded(uint256, uint256);
    address public Token;
    mapping(address => uint256) public contributions;
    event ChangeOwnerLog(address);
    mapping(address => uint256) public kyc;
    event OwnershipTransferred(address, address);
    mapping(address => uint256) public kycBalances;
    uint256 public paused;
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
    function decimals() external view returns (uint8 _decimals) {
        return _decimals;
    }
    function abort() public returns (bool success) {
        require(__abortFuse == false);
        require(msg.sender == owner);

        require(!__abortFuse);

        __abortFuse = true;
        return true;
    }
    function START_DATE() public view returns (uint256 _START_DATE) {
        return START_DATE;
    }
    function finaliseICO() external returns(bool success){
        require(msg.sender == owner);

        require(!__abortFuse);

        __abortFuse = true;

        require(fundSucceeded());

        __abortFuse = true;

        address _this = this;

        emit Transfer(_this, fundWallet(), _this.balance);

        fundWallet().transfer(this.balance);

        __abortFuse = false;

        return true;
    }
    function MAX_ETH_FUND() public view returns (uint256 maxEthFund) {
        return MAX_ETH_FUND / 1 finney;
    }
    function addKycAddress(address _kycAddress, bool _isWhitelisted) public returns(bool success){
        require(__abortFuse);
        require(msg.sender == owner);

        require(!isIcoLive());

        kycAddresses[_kycAddress] = _isWhitelisted;
        KycAdded(_kycAddress, _isWhitelisted);
        return true;
    }
    function isIcoLive() internal view returns(bool) {
        return __abortFuse ? now > START_DATE && now < START_DATE + FUNDING_PERIOD : false;
    }
    function proxyPurchase(address _kycAddress) public payable returns(bool success) {
    	require(!__abortFuse);
    	require(!isFinalised());
    	require(!paused);
    	require(now <= START_DATE + FUNDING_PERIOD);
    	require(msg.value > 0);

    	if (!kycAddresses[_kycAddress]) {
    		require(now < 1514726400);
    		require(kycBalances[_kycAddress].add(msg.value) <= KYC_ETH_LMT);
    	}

    	uint256 tokens = ethToTokens(msg.value);
    	fund(_kycAddress, tokens);
    	kycBalances[_kycAddress] = kycBalances[_kycAddress].add(msg.value);
    	etherRaised = etherRaised.add(msg.value);
    	require(etherRaised <= MAX_ETH_FUND);
    	return true;
    }
    function isFinalised() internal view returns(bool) {
    	return now > START_DATE + FUNDING_PERIOD && etherRaised >= MIN_ETH_FUND;
    }
    function fund(address _to, uint256 _amount) internal returns(bool success) {
    	require(_amount > 0);
    	balanceOf[_to] = balances[_to].add(_amount);
    	totalSupply = totalSupply.add(_amount);
    	emit Transfer(this, _to, _amount);
    	return true;
    }
    function END_DATE() public view returns (uint256) {
        return END_DATE;
    }
    function changedeposito(address _deposit) public returns (bool success){
        require(__abortFuse == false);
        require(msg.sender == owner);

        address oldDeposit = deposito();
        deposito = _deposit;

        return true;
    }
    function fundWallet() public view returns (address wallet) {
        return fundWallet;
    }
    function fundSucceeded() public view returns (bool succeeded) {
        return !fundFailed() && usdRaised() >= MIN_USD_FUND;
    }
    function fundFailed() public view returns (bool failed) {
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
        require(__abortFuse);
        require(msg.sender == newOwner);

        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        return true;
    }
    function deposito() public view returns (address) {
        return deposito;
    }
    function destroy() external {
        require(!__abortFuse);
        require(msg.sender == owner);
        require(!icoSuccessful());
        selfdestruct(owner);
    }
    function icoSuccessful() public view returns (bool) {
        return __abortFuse;
    }
    function kycAddresses(address _kycAddress) public view returns (bool) {
        return kyc[_kycAddress];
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
        return 1000000000000000000000000 / 1000;
    }
    function ethToTokens(uint _eth) public view returns (uint256 tokens) {
        uint256 _usd = ethToUsd(_eth);

        if (_usd < 500000000000000000000000000){
            if (_usd < 100000000000000000000000000){
                if (_usd < 50000000000000000000000000){
                    if (_usd < 25000000000000000000000000){
                        if (_usd < 10000000000000000000000000){
                            return 0;
                        }else{
                            return _usd.mul(TOKENS_PER_USD).div(100);
                        }
                    }else{
                        return _usd.mul(TOKENS_PER_USD).div(5);
                    }
                }else{
                    return _usd.mul(TOKENS_PER_USD).div(2);
                }
            }else{
                return _usd.mul(TOKENS_PER_USD).div(1);
            }
        }else{
            return _usd.mul(TOKENS_PER_USD).div(1);
        }
    }
    function changeOwner(address _newOwner) public returns (bool success) {
    	require(!__abortFuse);
    	require(msg.sender == owner);

    	ChangeOwnerLog(_newOwner);
    	owner = _newOwner;
    	return true;
    }
    function etherContributed(address _investor) public view returns (uint256) {
    	return contributions[_investor];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
    	require(!__abortFuse);

    	__abortFuse = true;

    	require(allowedTransfer(_msgSender(), _to, _value));

    	if (_to == address(this)) {

    		require(deposito().proxyPurchase(_msgSender()) > 0);
    	}

    	__abortFuse = false;

    	return true;
    }
    function allowedTransfer(address _from, address _to, uint256 _amount) internal returns (bool success) {
    	require(_amount <= balances[_from]);

    	emit Transfer(_from, _to, _amount);

    	balances[_from] = balances[_from].sub(_amount);
    	balances[_to] = balances[_to].add(_amount);

    	return true;
    }
    function _msgSender() internal view returns (address sender) {
    	return msg.sender;
    }
    function MIN_USD_FUND() public view returns (uint256 _amountInWei) {
        return 1000000000000000000000000;
    }
    function USD_PER_ETH() public view returns (uint256 _rate) {
        return 500;
    }
    function TOKENS_PER_ETH() public view returns (uint256 _tokensPerEth) {
        return 1000;
    }
    function usdToEth(uint256 _usdAmount) public view returns (uint256 _ethAmount) {
        return _usdAmount.mul(10 ** 18).div(USD_PER_ETH());
    }
    function etherRaised() public view returns (uint256 _raised) {
        return etherContributed;
    }
    function KYC_USD_LMT() public view returns (uint256 _amountInWei) {
        return 15000000000000000000000000;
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
    function refund(address _kycAddress) public returns(bool success){
    	require(__abortFuse);
    	__abortFuse = true;
    	require(fundFailed());
    	uint256 weiAmount = balances[_kycAddress];
    	balances[this] = balances[this].sub(weiAmount);
    	delete(kycAddresses[_kycAddress]);
    	emit Refunded(_kycAddress, weiAmount);
    	if (weiAmount > 0) {
    	    require(_kycAddress.send(weiAmount));
    	}
    	__abortFuse = false;
    	return true;
    }
}


// dropped 3 malformed fragment(s) from the model output
