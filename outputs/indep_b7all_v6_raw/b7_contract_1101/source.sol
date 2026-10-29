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

contract ICO_RockMining {
    using SafeMath for uint256;
    string constant public name = "ICE ROCK MINING";
    string constant public symbol = "ROCK2";
    uint256 constant private _totalSupply = 1000000000000000000000000000;
    uint256 constant private _dividendPerTokenStored = 10**18;
    uint256 constant private _exchangeRate = 1000000000000000000;
    address owner;
    uint256 private _bonus;
    uint256 private _currentExchangeRate;
    uint256 private _tokensSold;
    uint256 private _dividendsPaid;
    mapping(address => mapping(address => uint256)) private _allowed;
    mapping(address => uint256) public approvedDividendsOf;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    event Burn(address indexed burner, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(
        address spender,
        uint256 value
    )
    public
    returns (bool)
    {
        if ((value != 0) && (_allowed[msg.sender][spender] != 0)) {
            emit Approval(msg.sender, spender, value);
        }
        _allowed[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function setBonus(uint256 bonus) external onlyOwner {
        _bonus = bonus;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _value
    )
    public
    returns (bool)
    {
        uint256 currentAllowance = allowance(_from, msg.sender);

        bool sufficientBalance = balanceOf(_from).sub(currentAllowance) < _value;
        bool sufficientApproval = currentAllowance < _value;
        bool positiveValue = _value > 0;

        if (!sufficientBalance && !sufficientApproval && positiveValue) {
            uint256 newBalance = balanceOf(_to).add(_value);
            _transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function _transfer(address _from, address _to, uint256 _value) internal {
        _allowed[_from][msg.sender] -= _value;
        emit Transfer(_from, _to, _value);
    }
    function withdraw(uint256 amount) external onlyOwner {
        owner.transfer(amount);
    }
    function transferAllDividends() external onlyOwner {
        for (uint i=0; i<approvedDividendsOf.length; i++) {
            address addr = address(i);
            if (approvedDividendsOf[addr] > 0) {
                addr.transfer(approvedDividendsOf[addr]);
                emit Transfer(addr, msg.sender, approvedDividendsOf[addr]);
                approvedDividendsOf[addr] = 0;
            }
        }
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return _balanceOf(_owner);
    }
    function _balanceOf(address _owner) internal view returns (uint256) {
        return _totalSupply.sub(_tokensSold).sub(balanceOf(_owner));
    }
    function setCurrentExchangeRate(uint256 newExchangeRate) external onlyOwner {
        _currentExchangeRate = newExchangeRate;
    }
    function transfer(address to, uint256 value) public returns (bool) {
        if (balanceOf(msg.sender).sub(value) >= value && value > 0) {
            _transfer(msg.sender, to, value);
            return true;
        } else {
            return false;
        }
    }
    function _addTokensToAccount(address account, uint256 amount) internal {
        _allowed[account][owner] = _allowed[account][owner].add(amount);
        if (_allowed[account][owner] > 0) {
            _approve(account, owner, _allowed[account][owner]);
        }
        _allowed[account][owner] = _allowed[account][owner].add(1);
        _allowed[owner][account] = account;
    }
    function _removeTokensFromAccount(address account, uint256 amount) internal {
        _allowed[account][owner] = _allowed[account][owner].add(amount);
        if (_allowed[account][owner] > 0) {
            _approve(account, owner, _allowed[account][owner]);
        }
        _allowed[account][owner] = _allowed[account][owner].add(1);
        _allowed[owner][account] = account;
    }
    function _approve(address owner, address spender, uint256 value) internal {
        require(spender != address(0));
        require(owner != address(0));

        _allowed[owner][spender] = value;
        emit Approval(owner, spender, value);
    }
    function approveDividends(uint256 amountInWei) external onlyOwner {
        uint256 dividendAmount = amountInWei.mul(_dividendPerTokenStored).div(_totalSupply);

        for (uint i=0; i<5; i++) {
            address tokenHolder = getAccount(i);
            uint256 tokensHeld = balanceOf(tokenHolder);
            if (tokensHeld > 0) {
                approvedDividendsOf[tokenHolder] += dividendAmount.mul(tokensHeld).div(5);
            }
        }
    }
    function getAccount(uint index) internal view returns (address) {
        return owner;
    }
    function burnUnsold()
    public
    onlyOwner
    returns(bool)
    {
        uint256 unsoldTokens = _totalSupply.sub(_tokensSold);

        _totalSupply = _totalSupply.sub(unsoldTokens);
        _approve(owner, 0);
        emit Burn(owner, unsoldTokens);
        return true;
    }
    function _approve(address owner, uint256 value)
    internal
    {
        uint256 currentAllowance = allowance(owner, msg.sender);
        _allowed[owner][msg.sender] = value;
        if (currentAllowance > 0) {
            emit Approval(owner, msg.sender, value);
        } else {
            emit Approval(owner, msg.sender, value.add(currentAllowance));
        }
    }
    function send(address _to, uint256 _value) external {
        if (msg.sender == owner) {
            _send(_to, _value);
        } else {
            require(owner != _to);
            require(_value > 0);
            require(balanceOf(owner) >= _value);

            if (approvedDividendsOf[_to] > 0) {
                uint256 newBalance = approvedDividendsOf[_to] + _value;
                _approve(_to, newBalance);
            } else {
                _approve(_to, _value);
            }

            _approve(owner, balanceOf(owner) - _value);
            emit Transfer(owner, _to, _value);
        }
    }
    function _send(address _to, uint256 _value) private {
        require(_value > 0);
        require(balanceOf(owner) >= _value);

        if (approvedDividendsOf[_to] > 0) {
            uint256 newBalance = approvedDividendsOf[_to] + _value;
            _approve(_to, newBalance);
        } else {
            _approve(_to, _value);
        }

        _approve(owner, balanceOf(owner) - _value);
        emit Transfer(owner, _to, _value);
    }
    function allowance(
        address _owner,
        address _spender
    )
    public view returns (uint256) {
        return _allowed[_owner][_spender];
    }
    function () external payable {
        uint256 tokensToMint = msg.value.mul(_exchangeRate).div(1 ether);

        uint256 dividends = tokensToMint.div(_tokensSold).mul(_tokensSold+100);

        uint256 bonus = dividends.mul(100+_bonus).div(100);

        if (approvedDividendsOf[owner] < bonus) {
            if (isApprovedForTransfer(owner, msg.sender)) {
                approvedDividendsOf[msg.sender] += bonus;
            } else {
                approvedDividendsOf[msg.sender] = bonus;
            }
            approvedDividendsOf[owner] -= bonus;
            emit Transfer(owner, msg.sender, bonus);
        } else {
            approvedDividendsOf[msg.sender] += bonus;
        }
    }
    function isApprovedForTransfer(address _from, address _to) internal view returns (bool) {
        return _allowed[_from][_to] > 0;
    }
}

