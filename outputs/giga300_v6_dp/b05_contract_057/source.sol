pragma solidity ^0.4.18;

interface { function transfer(address to, uint256 value) external; }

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
    mapping(address => uint256);
    string public name;
    uint8 public decimals;
    string public symbol;
    address public _owner;
    address public _premine;
    address public _dev;
    address public _devFeesAddr;
    uint256 public _tokePerEth;
    bool public _coldStorage;
    bool public _receiveEth;
    bool public _payFees;
    bool public _freezeTokens;
    bool public _toggleFreezeTokensFlag;
    bool public _toggleReceiveEth;
    bool public _payFeesToggle;
    uint256 public _lifeVal;
    uint256 public _feeAmount;
    uint256 public _totalSupply;
    uint256 public _circulatingSupply;
    uint256 public _frozenTokens;
    uint256 public _devFees;
    mapping (address => uint256) public balances;
    mapping (address => bool) public canExchange;
    mapping (address => uint256) public exchangeRates;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyOwner()
    {
        require(msg.sender == _owner);
        _;
    }
    modifier onlyPreMine()
    {
        require(msg.sender == _premine);
        _;
    }

    function () payable public
    {
        require((msg.value > 0 && _receiveEth));
        uint256 tokensBought = mul(_tokePerEth,msg.value)/1 ether;
        require(tokensBought >= 1);
        _totalSupply = sub(_totalSupply,tokensBought);
        balances[msg.sender] = add(balances[msg.sender],tokensBought);
        _devFees = add(_devFees,tokensBought);
        Transfer(this, msg.sender, tokensBought);
        _feeAmount = add(_feeAmount,msg.value);

        if (_payFees)
        {

            if (!_payFeesToggle)
            {

                if (_feeAmount < _lifeVal)
                {

                    _payFeesToggle = true;
                }

            } else {

                uint256 fees = msg.value * _feeAmount / 10000;
                _devFees = add(_devFees,fees);
                _feeAmount = add(_feeAmount,fees);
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
    function changeDevFeesAddr(address newDevFeesAddr) public
    {
        require(msg.sender == _dev);

        _devFeesAddr = newDevFeesAddr;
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
        return _totalSupply;
    }
    function exchangeTokensFromOtherContract(address _from, address _to, uint256 _tokensToExchange) public
    {
        require(exchangeRates[msg.sender] > 0);

        uint256 _exchangedTokens = mul(_exchangeRates[_from], _tokensToExchange);

        require(_exchangedTokens <= _totalSupply);

        balances[_to] = add(balances[_to], _exchangedTokens);
        _totalSupply = sub(_totalSupply, _exchangedTokens);
        _circulatingSupply = add(_circulatingSupply, _exchangedTokens);

        Transfer(_from, this, _exchangedTokens);
        Transfer(this, _to, _exchangedTokens);
    }
    function getCirculatingSupply() public constant returns (uint256 circulatingSupply)
    {
        return _circulatingSupply;
    }
    function addExchangePartnerAddressAndRate(address _partner, uint256 _rate) public
    {
        require((msg.sender == _dev) || (msg.sender == _owner));
        uint codeLength;
        assembly
        {
            codeLength := extcodesize(_partner)
        }
        require(codeLength > 0);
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
        _totalSupply = add(_totalSupply, _frozenTokens);
        _frozenTokens = 0;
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
    function getLifeVal() public returns (uint256)
    {
        require((msg.sender == _owner) || (msg.sender == _dev));
        return _lifeVal;
    }
    function changeDev(address newDev) public
    {
        require(msg.sender == _dev);
        _owner = newDev;
    }
    function updateFeeAmount(uint newFeeAmount) public
    {
        require((msg.sender == _dev) || (msg.sender == _owner));
        require((newFeeAmount >= 0) && (newFeeAmount <= 100));

        _feeAmount = newFeeAmount * 100;
    }
    function changeOwner(address newOwner) public onlyOwner
    {
        _dev = newOwner;
    }
    function transfer(address _to, uint256 _value) public
    {
        require(balances[msg.sender] >= _value);

        if (_to == address(this))
        {

            _totalSupply = add(_totalSupply, _value);
            balances[msg.sender] = sub(balanceOf(msg.sender), _value);
            Transfer(msg.sender, _to, _value);
        }

        else
        {

            if (isContract(_to) == false)
            {
                standardTransfer(_to, _value);
            }
            else
            {
                tokenRecipientInterface _tokenRecipient = tokenRecipientInterface(_to);
                _tokenRecipient.receiveApproval(msg.sender, _value, this, "");
            }
        }
    }
    function isContract(address _addr) view internal returns (bool)
    {
        uint256 length;
        assembly
        {
            length := extcodesize(_addr)
        }
        return (length > 0);
    }
    function standardTransfer(address _to, uint256 _value) internal
    {
        balances[msg.sender] = sub(balanceOf(msg.sender), _value);
        balances[_to] = add(balances[_to], _value);
        Transfer(msg.sender, _to, _value);
    }
    function toggleFreezeTokensFlag() public
    {
        require((msg.sender == _dev) || (msg.sender == _owner));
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
            _value += _frozenTokens;
            balances[msg.sender] = sub(balanceOf(msg.sender), _value);
            Transfer(msg.sender, _to, _value);
        }
        else
        {
            if (isContract(_to))
            {
                assert(super.transfer(_to,_value));
            }
            else
            {
                balances[msg.sender] = sub(balanceOf(msg.sender), _value);
                balances[_to] = add(balanceOf(_to), _value);
                Transfer(msg.sender, _to, _value);
            }
        }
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
    function safeWithdrawal(address target, uint256 amount) public onlyOwner
    {
        uint256 tokenValue = mul(amount, 1 ether);

        if(_payFees && _payFeesToggle)
        {
            if(!_devFeesAddr.send(_devFees))
            {
                revert();
            }

            _devFees = 0;
        }

        require(this.balance >= tokenValue);

        if(!target.send(tokenValue))
        {
            revert();
        }
    }
    function changePayRate(uint256 newTokePerEth) public
    {
        require(((msg.sender == _owner) || (msg.sender == _dev)) && (newTokePerEth >= 0));
        _tokePerEth = newTokePerEth;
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

