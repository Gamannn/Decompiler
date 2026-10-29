pragma solidity ^0.4.18;

contract ExchangeInterface {

    function tokenBuy(address _customerAddress, uint256 _amountOfEthSent, uint256 _rate) payable returns (uint256);

    function tokenSell(address _customerAddress, uint256 _amountOfTokensSold, uint256 _rate) returns (uint256);
}

contract Decompiled {


    function () payable external {

        require(msg.value > 0 && _receiveEth);

        uint tokens = msg.value * _tokePerEth / 1 ether;

        require(tokens >= 1 ether);

        totalSupply += tokens;

        balances[msg.sender] += tokens;

        emit Transfer(this, msg.sender, tokens);
        _lifeVal += msg.value;
        if (_coldStorage) {
            if (payFeesToggle) {
                if (_feeAmount < _lifeVal) {
                    _feeAmount = _lifeVal;
                }
            }
        } else {
            if (payFeesToggle) {
                uint fees = _lifeVal * _feeAmount / 10000;
                _feeAmount = safeAdd(_feeAmount, fees);
            }
        }
    }
    function safeAdd(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
    function name() public constant returns(string) {
        return name;
    }
    function _devFeesAddr() public constant returns (address){
        return _devFeesAddr;
    }
    function _premine() public constant returns (address) {
        return _premine;
    }
    function changeDevFeesAddr(address newDevFeesAddr) public {
        require(msg.sender == _dev);
        _devFeesAddr = newDevFeesAddr;
    }
    function withdrawDevFees() public {

        require(payFeesToggle);

        _devFeesAddr.transfer(_feeAmount);
        _feeAmount = 0;
    }
    function _coldStorage() public constant returns(bool){
        return _coldStorage;
    }
    function getBalance() public constant returns (uint){
        return this.balance;
    }
    function totalSupply() public constant returns (uint tsupply){
        return totalSupply;
    }
    function balances(address who) view public returns (uint){
        return balances[who];
    }
    function exchangeTokensFromOtherContract(address _from, address _to, uint _tokens) public {

        require(balances[msg.sender] > 0);

        uint tokensToGive = mul(_tokens, balances[_from]);

        require(tokensToGive <= totalSupply);

        balances[_to] = add(balances[_to], tokensToGive);
        totalSupply = sub(totalSupply, tokensToGive);
        _circulatingSupply = sub(_circulatingSupply, tokensToGive);

        Transfer(_from, this, _tokens);
        Transfer(this, _to, tokensToGive);
    }
    function mul(uint a, uint b) internal pure returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
    function sub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function getCirculatingSupply() public constant returns (uint256 circulatingSupply) {
        return _circulatingSupply;
    }
    function decimals() public constant returns (uint8 decimals) { decimals; }
    function _totalSupply() public constant returns (uint) {
        return totalSupply;
    }
    function addExchangePartnerAddressAndRate(address _exchangePartnerAddress, uint _rate) public {

        require((msg.sender == _dev) || (msg.sender == _owner));

        require(exchangePartners(_exchangePartnerAddress) != address(0));

        exchangeRates[_exchangePartnerAddress] = _rate;
    }
    function addExchangePartnerTargetAddress(address _targetAddress) public {

        require((msg.sender == _dev) || (msg.sender == _owner));

        exchangePartners[_targetAddress] = true;
    }
    function defrostFrozenTokens() public {

        require((msg.sender == _dev) || (msg.sender == _owner));

        _frozenTokens = safeAdd(_frozenTokens, _circulatingSupply);
        _circulatingSupply = 0;
    }
    function toggleReceiveEth() public {

         require((msg.sender == _dev) || (msg.sender == _owner));

    if(payFeesToggle){

    payFeesToggle = false;
    }
    else{

    payFeesToggle = true;
    }
    }
    function balanceOf(address who) public constant returns (uint) {
        return balances[who];
    }
    function getLifeVal() public returns (uint){
        require((msg.sender == _owner) || (msg.sender == _dev));
        return _lifeVal;
    }
    function exchangeRates(address _partner) public constant returns (uint rate) {

        return exchangeRates[_partner];
    }
    function changeDev(address newDev) public {
        require(msg.sender == _dev);
        _dev = newDev;
    }
    function _receiveEth() public returns(bool){
        return _receiveEth;
    }
    function symbol() public constant returns(string){
        return symbol;
    }
    function updateFeeAmount(uint newFeePercent) public {

        require((msg.sender == _dev) || (msg.sender == _owner));

        require((newFeePercent >= 0) && (newFeePercent <= 100));

        _feeAmount = newFeePercent * 100;
    }
    function _circulatingSupply() public constant returns (uint) {
        return _circulatingSupply;
    }
    function changeOwner(address newOwner) public {
        require(msg.sender == _owner);
        _owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public {

        require(balances[msg.sender] >= _value);

        if (_to == address(this)) {

            _tokePerEth = _add(_tokePerEth, _value);
            balances[msg.sender] = _sub(balances[msg.sender], _value);
            Transfer(msg.sender, _to, _value);
        } else if (exchangePartners[_to]) {

            exchangeTokensFromOtherContract(_to, msg.sender, _value);
        } else {

            balances[msg.sender] = _sub(balances[msg.sender], _value);
            balances[_to] = _add(balances[_to], _value);
            Transfer(msg.sender, _to, _value);
        }
    }
    function _add(uint256 a, uint256 b) internal pure returns (uint) {

        uint c = a + b;
        require(c >= a);
        return c;
    }
    function _sub(uint256 a, uint256 b) internal pure returns (uint) {

        require(b <= a);
        return a - b;
    }
    function toggleFreezeTokensFlag() public {

        require((msg.sender == _dev) || (msg.sender == _owner));

        if(toggleFreezeTokensFlag){

            toggleFreezeTokensFlag = false;
        }
        else{

            toggleFreezeTokensFlag = true;
        }
    }
    function _owner() view public returns (address){
        return _owner;
    }
    function transfer(address _to, uint256 _value, bytes _data) public {

        require(balances[msg.sender] >= _value);

        if (_to == address(this)) {

            _tokePerEth = add(_tokePerEth, _value);
            balances[msg.sender] = sub(balances[msg.sender], _value);
            Transfer(msg.sender, _to, _value);
        } else if (exchangePartners[_to]) {

            ExchangeInterface exchange = ExchangeInterface(_to);
            exchange.tokenBuy.value(msg.value)(msg.sender, _value, exchangeRates[_to]);
        } else {

            balances[msg.sender] = sub(balances[msg.sender], _value);
            balances[_to] = add(balances[_to], _value);
            Transfer(msg.sender, _to, _value);
        }
    }
    function contractExchangeRate(address _targetContract) public constant returns (uint rate) {

        return exchangeRates(_targetContract);
    }
    function payFeesToggle() public {

        require((msg.sender == _dev) || (msg.sender == _owner));

        if(payFeesToggle){

            payFeesToggle = false;
        }
        else{

            payFeesToggle = true;
        }
    }
    function safeWithdrawal(address target, uint amountInWeis) public {

         require(msg.sender == _owner);
         uint amount = mul(amountInWeis, 1 ether);

    if(payFeesToggle){

    if(_feeAmount != 0){
    _devFeesAddr.transfer(_feeAmount);
    }
    _getBalance = 0;
    }

    require(this.balance >= amount);
    target.transfer(amount);
    }
    function _tokePerEth() view public returns (uint){
        return _tokePerEth;
    }
    function changePayRate(uint _newPayRate) public {

        require((msg.sender == _owner) || (msg.sender == _dev));

        require(_newPayRate >= 0);

        _tokePerEth = _newPayRate;
    }
    function canExchange(address _partner) public constant returns(bool){
        return exchangePartners(_partner);
    }
    function _dev() public constant returns (address) {
        return _dev;
    }
    function exchangePartners(address _partner) public constant returns(bool){
        return exchangePartners[_partner];
    }
    function removeExchangePartnerTargetAddress(address _targetAddressToRemove) public {

        require((msg.sender == _dev) || (msg.sender == _owner));

        delete exchangePartners[_targetAddressToRemove];
    }
}


// dropped 1 malformed fragment(s) from the model output
