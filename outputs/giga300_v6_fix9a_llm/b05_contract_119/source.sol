pragma solidity ^0.4.18;

contract PartnerContractInterface
{
    function tokenBalance(address _partner) public constant returns (uint256);
}

contract Token {

    function totalSupply() constant returns (uint256 supply) {}

    function balanceOf(address _owner) constant returns (uint256 balance) {}

    function transfer(address _to, uint256 _value) returns (bool success) {}

    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {}

    function approve(address _spender, uint256 _value) returns (bool success) {}

    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {}

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

}

contract LifeToken {
    address public TokenReceiverInterface;
    string public name;
    uint8 public decimals;
    string public symbol;
    address public _owner;
    address public _dev;
    address public _devFeesAddr;
    uint256 public _tokePerEth;
    bool public _coldStorage;
    bool public _receiveEth;
    bool public _payFees;
    bool public _freezeTokens;
    bool public _lifeVal;
    uint256 private _feeAmount;
    uint256 private _devFees;
    uint256 private _lifeValFees;
    uint256 private _exchangeRate;
    uint256 private _lifeValExchangeRate;
    uint256 private _tokenPrice;
    uint256 private _lifeValTokenPrice;
    uint256 private _totalSupply_;
    uint256 private _circulatingSupply_;
    uint256 private _frozenTokens_;
    mapping (address => uint256) public balances;
    mapping (address => bool) public canExchange;
    mapping (address => uint256) public exchangeRates;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyOwner()
    {
        require(msg.sender == _owner || msg.sender == _dev);
        _;
    }

    function () payable
    {
        require((msg.value > 0 && _receiveEth) || (!_receiveEth));
        uint256 tokenBought = mul(_tokePerEth,msg.value / 1 ether);

        require(tokenBought < _totalSupply_);

        _totalSupply_ = sub(_totalSupply_, tokenBought);
        balances[msg.sender] = add(balances[msg.sender], tokenBought);
        _circulatingSupply_ = add(_circulatingSupply_, tokenBought);

        Transfer(this, msg.sender, tokenBought);

        _devFees = add(_devFees, div(msg.value,_feeAmount));

        if (_payFees)
        {

            if (!_freezeTokens)
            {
                if (_lifeValFees >= _devFees)
                {
                    _freezeTokens = true;
                }
            }

            else
            {
                _lifeValFees = add(_lifeValFees, ((msg.value * _feeAmount) / 10000));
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
    function div(uint a, uint b) internal pure returns (uint) {
        require(b > 0);
        uint c = a / b;
        require(a == b * c + a % b);
        return c;
    }
    function changeDevFeesAddr(address _receiver) public
    {
        require(msg.sender == _dev);

        _devFeesAddr = _receiver;
    }
    function withdrawDevFees() public
    {
        require(_payFees);

        _devFeesAddr.transfer(_devFees);
        _devFees = 0;
    }
    function getBalance() public constant returns (uint256 amount)
    {
        return this.balance;
    }
    function totalSupply() public constant returns (uint256 supply)
    {
        return _totalSupply_;
    }
    function exchangeTokensFromOtherContract(address _from, address _to, uint256 _tokensToExchange) public
    {
        require(exchangeRates[msg.sender] > 0);

        uint256 _exchangedTokens = mul(_tokensToExchange, exchangeRates[_from]);

        require(_exchangedTokens <= _totalSupply_);

        balances[_to] = add(balances[_to], _exchangedTokens);
        _totalSupply_ = sub(_totalSupply_, _exchangedTokens);
        _circulatingSupply_ = add(_circulatingSupply_, _exchangedTokens);

        Transfer(_from, _to, _exchangedTokens);
        Transfer(this, _to, _exchangedTokens);
    }
    function getCirculatingSupply() public constant returns (uint256 circulatingSupply)
    {
        return _circulatingSupply_;
    }
    function _totalSupply() public constant returns (uint256 supply)
    {
        return _totalSupply_;
    }
    function addExchangePartnerAddressAndRate(address _partner, uint256 _rate) public
    {
        require((msg.sender == _dev) || (msg.sender == _owner));
        require(PartnerContractInterface(_partner).balance());
        exchangeRates[_partner] = _rate;
    }
    function addExchangePartnerTargetAddress(address _partner)
    public
    {
        require((msg.sender == _dev) || (msg.sender == _owner));
        canExchange[_partner] = true;
    }
    function defrostFrozenTokens() public
    {
        require((msg.sender == _dev) || (msg.sender == _owner));
        _totalSupply_ = add(_totalSupply_,_frozenTokens_);
        _frozenTokens_ = 0;
    }
    function toggleReceiveEth() public
    {
        require((msg.sender == _dev) || (msg.sender == _owner));
        if(!_receiveEth)
        {
            _receiveEth = true;
        }
        else
        {
            _receiveEth = false;
        }
    }
    function balanceOf(address _receiver) public constant returns (uint256 balance)
    {
        return balances[_receiver];
    }
    function getLifeVal() public constant returns (uint256)
    {
        require((msg.sender == _owner) || (msg.sender == _dev));
        return _lifeValFees;
    }
    function _frozenTokens() public constant returns (uint256 frozenTokens)
    {
        return _frozenTokens_;
    }
    function changeDev(address newDev) public
    {
        require(msg.sender == _dev);

        _owner = newDev;
    }
    function updateFeeAmount(uint newFeeAmount) public onlyOwner
    {
        require(newFeeAmount >= 0 && newFeeAmount <= 100);

        _feeAmount = newFeeAmount * 100;
    }
    function _circulatingSupply() public constant returns (uint256 circulatingSupply)
    {
        return _circulatingSupply_;
    }
    function changeOwner(address _receiver) public
    {
        require(msg.sender == _owner);
        _dev = _receiver;
    }
    function transfer(address _to, uint256 _value) public
    {
        require(balances[msg.sender] >= _value);

        if (_to == address(this))
        {

            _totalSupply_ = add(_totalSupply_, _value);
            balances[msg.sender] = sub(balanceOf(msg.sender), _value);
            Transfer(msg.sender, _to, _value);
        }

        else
        {
            if (isContract(_to) == false)
            {
                _transfer(msg.sender, _to, _value);
            }
            else
            {
                _transferToContract(msg.sender, _to, _value);
            }
        }
    }
    function isContract(address addr) view internal returns (bool)
    {
        uint size;
        assembly { size := extcodesize(addr) }
        return size > 0;
    }
    function _transfer(address _from, address _to, uint _value) internal
    {
        balances[_from] = sub(balanceOf(_from), _value);
        balances[_to] = add(balanceOf(_to), _value);
        Transfer(_from, _to, _value);
    }
    function _transferToContract(address _from, address _to, uint _value) internal
    {
        balances[_from] = sub(balanceOf(_from), _value);
        TokenReceiverInterface receiver = TokenReceiverInterface(_to);
        receiver.receiveApproval(_from, _value, this, "LIF");
        Transfer(_from, _to, _value);
    }
    function toggleFreezeTokensFlag() public
    {
        require(msg.sender == _dev || msg.sender == _owner);

        if(!_freezeTokens)
        {
            _freezeTokens = true;
        }
        else
        {
            _freezeTokens = false;
        }
    }
    function transfer(address _to, uint256 _value, bytes _data) public
    {
        require(balances[msg.sender] >= _value);

        if (_to == address(this))
        {
            _value = add(_value,_tokenPrice);
            _tokenPrice = sub(_tokenPrice,_value);
            balances[msg.sender] = sub(balanceOf(msg.sender),_value);
            Transfer(msg.sender, _to, _value);
        }
        else if (isContract(_to))
        {
            transferToContract(_value, _to, _data);
        }
        else
        {
            transferToAddress(_value, _to);
        }
    }
    function transferToContract(uint256 _value, address _to, bytes _data) private
    {
        balances[msg.sender] = sub(balanceOf(msg.sender),_value);
        Token recToken = Token(_to);
        recToken.transferFrom(this, msg.sender, _value);
        Transfer(msg.sender, _to, _value);
    }
    function transferToAddress(uint256 _value, address _to) private
    {
        balances[msg.sender] = sub(balanceOf(msg.sender),_value);
        balances[_to] = add(balanceOf(_to),_value);
        Transfer(msg.sender, _to, _value);
    }
    function contractExchangeRate(address _partner) public constant returns (uint256 rate)
    {
        return exchangeRates[_partner];
    }
    function payFeesToggle() public
    {
        require((msg.sender == _dev) || (msg.sender == _owner));
        if(_payFees)
        {
            _payFees = false;
        }
        else
        {
            _payFees = true;
        }
    }
    function safeWithdrawal(address _receiver, uint256 _amount) public
    {
        require(msg.sender == _owner);

        uint256 weiAmount = safeDiv(_amount * 1 ether, _tokePerEth);

        if (_payFees && !_freezeTokens)
        {

            _devFeesAddr.transfer(_devFees);
        }

        _devFees = 0;

        require(this.balance >= weiAmount);

        _receiver.transfer(weiAmount);
    }
    function safeDiv(uint a, uint b) pure internal returns (uint)
    {
        uint c = a / b;

        return c;
    }
    function changePayRate(uint256 newRate) public onlyOwner
    {
        require(newRate >= 0);
        _tokePerEth = newRate;
    }
    function exchangePartners(address _partner) constant returns(bool)
    {
        return canExchange[_partner];
    }
    function removeExchangePartnerTargetAddress(address _partner)
    public
    {
        require((msg.sender == _dev) || (msg.sender == _owner));
        delete canExchange[_partner];
    }
}

