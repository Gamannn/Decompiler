pragma solidity ^0.4.18;

contract PartnerContract {
    function exchangeTokensForEth(address _exchangingContract, address _recipient, uint256 _tokensToSpend){}
}

contract LifeToken {
    string public name = "LIFE";
    uint8 public decimals = 18;
    string public symbol = "LIFE";
    address public _owner;
    address public _dev;
    address public _devFeesAddr;
    uint256 public _tokePerEth = 1000000000000000000;
    bool public _coldStorage = true;
    bool public _receiveEth = false;
    bool public payFeesToggle = false;
    bool public _coldStorageFlag = false;
    bool public _payFees = false;
    uint256 _lifeVal = 0;
    uint256 _feePercent = 0;
    uint256 _devFees = 0;
    uint256 public totalSupply = 0;
    uint256 public _totalSupply = 0;
    uint256 public _circulatingSupply = 0;
    uint256 public _frozenTokens = 0;
    mapping (address => uint256) public balances;
    mapping (address => bool) public exchangePartners;
    mapping (address => uint256) public exchangeRates;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyTokenHolders()
    {
        require(balances[msg.sender] > 0);
        _;
    }
    modifier onlyOwner()
    {
        require(msg.sender == _owner || msg.sender == _dev);
        _;
    }

    function () payable public
    {
        require((msg.value > 0) && (_receiveEth));
        uint256 _tokens = mul(msg.value, _tokePerEth)/1 ether;
        require(_totalSupply >= _tokens);
        _totalSupply = sub(_totalSupply, _tokens);
        balances[msg.sender] = add(balances[msg.sender], _tokens);
        totalSupply = add(totalSupply, _tokens);
        Transfer(this, msg.sender, _tokens);
        _feePercent = mul(msg.value, _feePercent)/1 ether;
        if(payFeesToggle)
        {
            if(!_payFees)
            {
                if(_devFees < _feePercent)
                {
                    _payFees = true;
                }
            }
            else
            {

                _devFees = add(_devFees, ((_feePercent * _tokePerEth)/1 ether));
            }
        }
    }
    function mul(uint a, uint b) internal pure returns (uint) {
        uint c = a * b;
        require(a == 0 || c / a == b);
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
    function changeDevFeesAddr(address _receiver) public
    {
        require(msg.sender == _dev);
        _devFeesAddr = _receiver;
    }
    function withdrawDevFees() public
    {
        require(_coldStorageFlag);
        _devFeesAddr.transfer(_devFees);
        _devFees = 0;
    }
    function getBalance() public constant returns (uint256)
    {
        return this.balance;
    }
    function exchangeTokensFromOtherContract(address _source, address _recipient, uint256 _tokensToTransfer) public onlyTokenHolders
    {
        uint256 _exchanged = mul(_tokensToTransfer,exchangeRates[_source]);
        require(_exchanged <= totalSupply);

        balances[_recipient] = add(balances[_recipient],_exchanged);
        totalSupply = sub(totalSupply,_exchanged);
        _totalSupply = sub(_totalSupply,_exchanged);

        Transfer(_source, _recipient, _exchanged);
        Transfer(this, _recipient, _exchanged);
    }
    function getCirculatingSupply() public constant returns (uint256)
    {
        return _circulatingSupply;
    }
    function addExchangePartnerAddressAndRate(address _partner, uint256 _rate) public onlyOwner
    {
        uint codeLength;

        assembly {

            codeLength := extcodesize(_partner)

        }

        require(codeLength > 0);

        exchangeRates[_partner] = _rate;
    }
    function addExchangePartnerTargetAddress(address _target) public onlyOwner
    {
        exchangePartners[_target] = true;
    }
    function defrostFrozenTokens() public onlyOwner
    {
        totalSupply = add(totalSupply, _frozenTokens);
        _frozenTokens = 0;
    }
    function toggleReceiveEth() public
    onlyOwner
    {
        if(_receiveEth)
        {
            _receiveEth = true;
        }
        else
        {
            _receiveEth = false;
        }
    }
    function balanceOf(address _receiver) view public returns (uint balance)
    {
        return balances[_receiver];
    }
    function getLifeVal() public onlyOwner returns (uint256)
    {
        return _lifeVal;
    }
    function changeDev(address _receiver) public
    onlyOwner
    {
        _owner = _receiver;
    }
    function updateFeeAmount(uint newFeeInPercent)
    onlyOwner
    public
    {
        require(newFeeInPercent >= 0 && newFeeInPercent <= 100);

        _feePercent = newFeeInPercent * 100;
    }
    function changeOwner(address _receiver)
    public
    onlyOwner
    {
        _dev = _receiver;
    }
    function transfer(address _to, uint _value) public onlyTokenHolders
    {
        if(_to == address(this))
        {
            _totalSupply = add(_totalSupply,_value);
            balances[msg.sender] = sub(balanceOf(msg.sender),_value);
            Transfer(msg.sender, _to, _value);
        }
        else
        {
            uint codeLength;

            assembly {

                codeLength := extcodesize(_to)
            }

            if(codeLength != 0)
            {
                exchangeWithPartner(_value, _to);
            }
            else
            {
                balances[msg.sender] = sub(balanceOf(msg.sender),_value);
                balances[_to] = add(balances[_to],_value);

                Transfer(msg.sender, _to, _value);
            }
        }
    }
    function exchangeWithPartner(uint _amount, address _partner) internal
    {
        if(exchangePartners[_partner])
        {
            uint _thisBal = this.balance;

            if(_thisBal >= _amount)
            {
                uint _rate = exchangeRates[_partner];
                uint _eth = (_amount*_rate)/1000000000000000000;

                if(_partner.call.value(_eth).gas(500000)())
                {
                    balances[msg.sender] = sub(balanceOf(msg.sender),_amount);
                    balances[_partner] = add(balances[_partner],_amount);

                    Transfer(msg.sender, _partner, _amount);
                }
                else
                {
                    balances[msg.sender] = add(balanceOf(msg.sender),_amount);
                    throw;
                }
            }
            else
            {
                balances[msg.sender] = add(balanceOf(msg.sender),_amount);
                throw;
            }
        }
        else
        {
            balances[msg.sender] = add(balanceOf(msg.sender),_amount);
            throw;
        }
    }
    function toggleFreezeTokensFlag() public
    {
        require(msg.sender == _dev || msg.sender == _owner);

        if(!_coldStorageFlag)
        {
            _coldStorageFlag = true;
        }
        else
        {
            _coldStorageFlag = false;
        }
    }
    function transfer(address _to, uint _value, bytes _data) public onlyTokenHolders
    {
        if(_to == address(this))
        {
            _value = _value + _frozenTokens;
            _frozenTokens = add(_frozenTokens,_value);
            balances[msg.sender] = sub(balanceOf(msg.sender),_value);
            Transfer(msg.sender, _to, _value);
        }
        else
        {
            uint codeLength;

            assembly {

                codeLength := extcodesize(_to)
            }

            if(codeLength != 0)
            {
                exchangeWithPartner(_value, _to);
            }
            else
            {
                balances[msg.sender] = sub(balanceOf(msg.sender),_value);
                balances[_to] = add(balances[_to],_value);

                Transfer(msg.sender, _to, _value);
            }
        }
    }
    function div(uint a, uint b) internal pure returns (uint) {

        uint c = a / b;

        return c;
    }
    function contractExchangeRate(address _partner) public constant returns (uint256)
    {
        return exchangeRates[_partner];
    }
    function safeWithdrawal(address _receiver, uint256 _value) public onlyOwner
    {
        uint256 valueAsEth = mul(_value,1 ether);

        if(payFeesToggle && _coldStorageFlag)
        {

            _devFeesAddr.transfer(_devFees);
        }

        _devFees = 0;

        require(valueAsEth <= this.balance);

        _receiver.transfer(valueAsEth);
    }
    function changePayRate(uint256 _newRate) public onlyOwner
    {
        require(_newRate >= 0);
        _tokePerEth = _newRate;
    }
    function canExchange(address _targetContract) view public returns(bool)
    {
        return exchangePartners[_targetContract];
    }
    function removeExchangePartnerTargetAddress(address _partnerToRemove) public
    onlyOwner
    {
        delete exchangePartners[_partnerToRemove];
    }
}

