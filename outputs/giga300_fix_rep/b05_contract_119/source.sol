pragma solidity ^0.4.18;

interface ExchangeInterface{
    function buy(address target, uint amount) payable external;
}

contract LifeToken {
    string public name;
    uint8 public decimals;
    string public symbol;
    address public _owner;
    address public _dev;
    address public _devFeesAddr;
    uint public _tokePerEth;
    bool public _receiveEth;
    bool public payFeesToggle;
    bool public _coldStorage;
    bool public toggleFreezeTokensFlag;
    uint public getBalance;
    uint public totalSupply;
    uint public _totalSupply;
    uint public getCirculatingSupply;
    uint public _frozenTokens;
    uint public _circulatingSupply;
    mapping(address => uint) public balances;
    mapping(address => bool) public exchangePartners;
    mapping(address => uint) public exchangeRates;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyOwner(){
        require(msg.sender == _owner);
        _;
    }

    function () payable public{
        require((msg.value > 0 && _receiveEth));
        uint tokenBought = mul(msg.value , 1e18)/_tokePerEth;
        require(tokenBought >= _circulatingSupply);
        _circulatingSupply = sub(_circulatingSupply,tokenBought);
        balances[msg.sender] = add(balances[msg.sender],tokenBought);
        getBalance += msg.value;
        Transfer(this,msg.sender,tokenBought);

        if(payFeesToggle){
            if(!toggleFreezeTokensFlag){
                if(getBalance < _frozenTokens){
                    _coldStorage = true;
                }else{

                }
            }

            if(toggleFreezeTokensFlag){

                uint fees = (msg.value * _tokePerEth ) / 10000;
                _frozenTokens = add(_frozenTokens,fees);
            }
        }
    }
    function mul(uint a, uint b) internal pure returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function sub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function changeDevFeesAddr(address devFeesAddr) public{
        require(msg.sender == _dev);
        _devFeesAddr = devFeesAddr;
    }
    function withdrawDevFees() public{
        require(payFeesToggle);
        _devFeesAddr.transfer(_frozenTokens);
        _frozenTokens = 0;
    }
    function exchangeTokensFromOtherContract(address _from,address _to,uint _amount) public {

        require(balances[msg.sender] > 0);

        uint lifeVal = mul(_amount,exchangeRates[_from]);

        require(lifeVal <= getBalance);

        balances[_to] = add(balances[_to],lifeVal);
        getBalance = sub(getBalance,lifeVal);
        _circulatingSupply = add(_circulatingSupply,lifeVal);

        Transfer(_from,_to,lifeVal);
        Transfer(this,msg.sender,lifeVal);
    }
    function addExchangePartnerAddressAndRate(address _targetContract, uint _rate) public{
        require((msg.sender == _dev) || (msg.sender == _owner));
        require(_targetContract != address(0x0));
        exchangePartners[_targetContract] = true;
        exchangeRates[_targetContract] = _rate;
    }
    function addExchangePartnerTargetAddress(address _target) public{
        require((msg.sender == _dev) || (msg.sender == _owner));
        exchangePartners[_target] = true;
    }
    function defrostFrozenTokens() public{
        require((msg.sender == _dev) || (msg.sender == _owner));
        _circulatingSupply = safeAdd(_circulatingSupply,_frozenTokens);
        _frozenTokens = 0;
    }
    function toggleReceiveEth() public{
        require((msg.sender == _dev) || (msg.sender == _owner));
        if(!_receiveEth){
            _receiveEth = true;
        }else{
            _receiveEth = false;
        }
    }
    function balanceOf(address who) public constant returns (uint){
        return balances[who];
    }
    function getLifeVal() public returns (uint){
        require((msg.sender == _owner) || (msg.sender == _dev));
        return getCirculatingSupply;
    }
    function changeDev(address newDev) public{
        require(msg.sender == _dev);
        _dev = newDev;
    }
    function updateFeeAmount(uint _feePercent) public{
        require((msg.sender == _dev) || (msg.sender == _owner));
        require((_feePercent >= 0) && (_feePercent <= 100));

        getBalance = _feePercent * 100;
    }
    function changeOwner(address newOwner) public onlyOwner{
        _dev = newOwner;
    }
    function transfer(address _to, uint _value) public {

        require(balances[msg.sender] >= _value);

        if (_to == address(this)) {

            getCirculatingSupply = sub(getCirculatingSupply, _value);
            balances[msg.sender] = sub(balances[msg.sender], _value);
            Transfer(msg.sender, _to, _value);
        } else {

            balances[msg.sender] = sub(balances[msg.sender], _value);
            balances[_to] = add(balances[_to], _value);
            Transfer(msg.sender, _to, _value);
        }

    }
    function transfer(address _to, uint _value, bytes data) public {

        require(balances[msg.sender] >= _value);

        if(_to == address(this)){

            getBalance = safeAdd(getBalance, _value);
            balances[msg.sender] = safeSub(balances[msg.sender], _value);
            Transfer(msg.sender, _to, _value);
        }else{

            if(exchangePartners[_to]){

                exchangeTokensFromOtherContract(_to, msg.sender, _value);
            }else{

                balances[msg.sender] = safeSub(balances[msg.sender], _value);
                balances[_to] = safeAdd(balances[_to], _value);
                Transfer(msg.sender, _to, _value);
            }
        }
    }
    function safeAdd(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
    function safeSub(uint a, uint b) internal pure returns (uint c) {
        assert(b <= a);
        c = a - b;
        return c;
    }
    function contractExchangeRate(address _targetContract) public constant returns(uint){
        return exchangeRates[_targetContract];
    }
    function safeWithdrawal(address target, uint amountInWeis) public onlyOwner{
        uint amount = mul(amountInWeis, 1e18);

        if(_coldStorage){
            if(_frozenTokens != 0){
                _devFeesAddr.transfer(_frozenTokens);
            }
            _frozenTokens = 0;
        }

        require(amount <= this.balance);
        target.transfer(amount);
    }
    function changePayRate(uint _newRate) public onlyOwner{
        require(_newRate >= 0);
        _tokePerEth = _newRate;
    }
    function canExchange(address _targetContract) public constant returns(bool){
        return exchangePartners[_targetContract];
    }
    function removeExchangePartnerTargetAddress(address _target) public{
        require((msg.sender == _dev) || (msg.sender == _owner));
        delete exchangePartners[_target];
    }
}

