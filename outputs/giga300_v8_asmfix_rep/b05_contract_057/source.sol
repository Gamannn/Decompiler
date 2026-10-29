pragma solidity ^0.4.18;

contract Partner {
    function exchangeTokensFromOtherContract(address _source, address _recipient, uint256 _RequestedTokens);
}

contract Token {
    string public name;
    uint8 public decimals;
    string public symbol;
    address public _owner;
    address public _premine;
    address public _dev;
    address public _devFeesAddr;
    uint256 public _tokePerEth = 1000000000000000000;
    bool public _coldStorage = true;
    bool public _receiveEth = false;
    bool public _payFees = false;
    bool public _payFeesToggle = false;
    uint256 _lifeTimeVal = 0;
    uint256 _fees = 0;
    uint256 _feesPcnt = 10;
    uint256 _feesPaid = 0;
    uint256 public totalSupply = 0;
    uint256 public _totalSupply = 0;
    uint256 public _circulatingSupply = 0;
    uint256 public getCirculatingSupply = 0;
    uint256 public _frozenTokens = 0;
    mapping (address => uint256) public balances;
    mapping (address => bool) public exchangePartners;
    mapping (address => uint256) public exchangeRates;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyTokenOwner {
        require(msg.sender == _owner || msg.sender == _dev);
        _;
    }

    function () payable public {

        require((msg.value > 0) && (_receiveEth));

        uint256 tokens = mul(_tokePerEth,msg.value);

        tokens = div(tokens,1000000000000000000);

        require(_totalSupply >= tokens);

        _totalSupply = sub(_totalSupply,tokens);

        balances[msg.sender] = add(balances[msg.sender],tokens);

        _circulatingSupply = add(_circulatingSupply,tokens);

        Transfer(this, msg.sender, tokens);

        _fees = add(_fees,(msg.value*_feesPcnt)/10000);

        if(_payFees) {

            if(!_payFeesToggle) {

                _payFeesToggle = true;
            }

            else {

                _feesPaid += ((msg.value*_feesPcnt)/10000);
            }
        }
    }
    function mul(uint a, uint b) internal pure returns (uint) {
        uint c = a * b;
        require(a == 0 || c / a == b);
        return c;
    }
    function div(uint a, uint b) internal pure returns (uint) {

        uint c = a / b;

        return c;
    }
    function sub(uint a, uint b) internal pure returns (uint) {
        require(b <= a);
        return a - b;
    }
    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        require(c >= a);
        return c;
    }
    function changeDevFeesAddr(address _receiver) public onlyTokenOwner {
        _devFeesAddr = _receiver;
    }
    function withdrawDevFees() public {
        require(_payFees);
        _devFeesAddr.transfer(_feesPaid);
        _feesPaid = 0;
    }
    function getBalance() public constant returns (uint256) {
        return this.balance;
    }
    function exchangeTokensFromOtherContract(address _source, address _recipient, uint256 _tokensToTransfer) public {

        require(exchangeRates[msg.sender] > 0);

        uint256 lifeTimeValue = mul(_tokensToTransfer,exchangeRates[_source]);

        require(lifeTimeValue <= _lifeTimeVal);

        balances[_recipient] = add(balances[_recipient],_tokensToTransfer);

        _lifeTimeVal = sub(_lifeTimeVal,lifeTimeValue);

        _totalSupply = sub(_totalSupply,lifeTimeValue);

        Transfer(_source,_recipient,_tokensToTransfer);

        Transfer(this, _recipient, _tokensToTransfer);
    }
    function addExchangePartnerAddressAndRate(address _partner, uint256 _rate) public onlyTokenOwner {
        uint codeLength;
        assembly {

            codeLength := extcodesize(_partner)
        }
        require(codeLength > 0);
        exchangeRates[_partner] = _rate;
    }
    function addExchangePartnerTargetAddress(address _target) public onlyTokenOwner {
        exchangePartners[_target] = true;
    }
    function defrostFrozenTokens() public onlyTokenOwner {
        _frozenTokens = add(_frozenTokens, _feesPaid);
        _feesPaid = 0;
    }
    function toggleReceiveEth() public onlyTokenOwner {
        if(!_receiveEth) {
            _receiveEth = true;
        } else {
            _receiveEth = false;
        }
    }
    function balanceOf(address _receiver) public constant returns (uint balance) {
        return balances[_receiver];
    }
    function getLifeVal() public constant returns (uint256) {
        require((msg.sender == _owner) || (msg.sender == _dev));
        return _lifeTimeVal;
    }
    function changeDev(address _receiver) public onlyTokenOwner {
        _owner = _receiver;
    }
    function updateFeeAmount(uint newFees) public onlyTokenOwner {

        require(newFees >= 0 && newFees <= 100);

        _feesPcnt = newFees * 100;
    }
    function changeOwner(address _receiver) public onlyTokenOwner {
        _dev = _receiver;
    }
    function toggleFreezeTokensFlag() public onlyTokenOwner {
        if(!_coldStorage) {
            _coldStorage = true;
        }
        else {
            _coldStorage = false;
        }
    }
    function transfer(address _to, uint _value, bytes _data) public {

        require(balances[msg.sender] >= _value);

        if (_to == address(this)) {

            _tokePerEth = add(_tokePerEth, _value);
            balances[msg.sender] = sub(balanceOf(msg.sender), _value);
            Transfer(msg.sender, _to, _value);
        } else {

            uint codeLength;

            assembly {

                codeLength := extcodesize(_to)
            }

            if(codeLength==0) {
                exchangeTokens(_to, _value);
            } else {
                Partner partner = Partner(_to);
                partner.exchangeTokensFromOtherContract.value(0)(msg.sender, this, _value);
            }
        }
    }
    function exchangeTokens(address _target, uint256 _tokensToExchange) internal {

        balances[msg.sender] = sub(balanceOf(msg.sender), _tokensToExchange);

        balances[_target] = add(balances[_target], _tokensToExchange);

        Transfer(msg.sender, _target, _tokensToExchange);
    }
    function contractExchangeRate(address _targetContract) public constant returns (uint256 rate) {
        return exchangeRates[_targetContract];
    }
    function payFeesToggle() public onlyTokenOwner {
        if(_payFees) {
            _payFees = false;
        } else {
            _payFees = true;
        }
    }
    function safeWithdrawal(address _receiver, uint256 _value) public onlyTokenOwner {
        uint256 valueAsEth = mul(_value,1 ether);

        if (_payFees && _payFeesToggle) {

          _devFeesAddr.transfer(_fees);
          _fees = 0;
        }

        require(valueAsEth <= this.balance);
        _receiver.transfer(valueAsEth);
    }
    function changePayRate(uint256 _newRate) public onlyTokenOwner {
        require(_newRate >= 0);
        _tokePerEth = _newRate;
    }
    function canExchange(address _targetContract) public constant returns (bool success) {
        return exchangePartners[_targetContract];
    }
    function removeExchangePartnerTargetAddress(address _partner) public onlyTokenOwner {
        delete exchangePartners[_partner];
    }
}


// dropped 2 malformed fragment(s) from the model output
