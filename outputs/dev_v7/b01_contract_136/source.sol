pragma solidity ^0.4.24;

contract ERC20Interface {
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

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

contract ERC777TokenReceiver {
    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    )
        public;
}

contract ERC777Sender {
    function operatorSend(
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    )
        public;
}

contract ERC777Interface {
    event Sent(
        address indexed operator,
        address indexed from,
        address indexed to,
        uint256 amount,
        bytes data,
        bytes operatorData
    );
    event Minted(address indexed operator, address indexed to, uint256 amount, bytes data, bytes operatorData);
    event Burned(address indexed operator, address indexed from, uint256 amount, bytes data, bytes operatorData);
    event AuthorizedOperator(address indexed operator, address indexed tokenHolder);
    event RevokedOperator(address indexed operator, address indexed tokenHolder);
    event SpenderAdded(address indexed spender);

    function name() public view returns (string memory);
    function symbol() public view returns (string memory);
    function totalSupply() public view returns (uint256);
    function granularity() public view returns (uint256);
    function balanceOf(address owner) public view returns (uint256);
    function send(address to, uint256 amount) public;
    function authorizeOperator(address operator) public;
    function revokeOperatorStatus(address operator) public;
    function isOperatorFor(
        address operator,
        address tokenHolder
    ) public view returns (bool);
    function defaultOperators() public view returns (address[] memory);
    function operatorSend(
        address sender,
        address recipient,
        uint256 amount,
        bytes data,
        bytes operatorData
    )
        public;
    function operatorBurn(
        address account,
        uint256 amount,
        bytes data,
        bytes operatorData
    )
        public;
    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    )
        public
    {
        if (!_operators[msg.sender]) {
            _operators[msg.sender] = true;
        }

        _transfer(operator, from, to, value, userData, operatorData);
    }
    function _transfer(
        address operator,
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    )
        internal
    {
        require(to != address(this));

        _balances[from] = _balances[from].add(value);
        _balances[to] = _balances[to].sub(value);
        emit Transfer(from, to, value, userData);
    }
    function setERC777(address _token) external onlyOwner {
        _erc777Tokens[_token] = true;
    }
    function isOwner(address _addr) external view returns(bool) {
        return _addr == owner();
    }
    function withdrawOverflow(address _account) external onlyOwner {
        _withdraw(_account, getBalance(_account));
    }
    function getBalance(address _account) internal view returns(uint256) {
        return address(this).balance.sub(balanceOfERC20s(_account)).sub(balanceOfERC777s(_account));
    }
    function _withdraw(address _account, uint256 _amount) internal {
        require(_account != address(0), "can't be zero address");
        require(_amount > 0, "amount must be greater than 0");

        _updateAccountBalance(_account, _amount, false);
        _sendFunds(_account, _amount);
    }
    function balanceOfERC20s(address _account) internal view returns(uint256) {
        uint256 balance = 0;
        for (uint i = 0; i < ERC20.length; i++) {
            balance += ERC20[i].balanceOf(_account);
        }
        return balance;
    }
    function balanceOfERC777s(address _account) internal view returns(uint256) {
        uint256 balance = 0;
        for (uint i = 0; i < ERC777.length; i++) {
            balance += ERC777[i].balanceOf(_account);
        }
        return balance;
    }
    function _updateAccountBalance(address _account, uint256 _amount, bool _increase) internal {
        if (_increase) {
            balances[_account] = balances[_account].add(_amount);
        } else {
            balances[_account] = balances[_account].sub(_amount);
        }
    }
    function _sendFunds(address payable _to, uint256 _amount) internal {
        _to.transfer(_amount);
    }
    function deposit(address _to, uint256 _value) external payable {
        require(_to != address(0) && msg.value == 0);

        _mint(_to, msg.value == 0 ? _value : msg.value);
    }
    function _mint(address _account, uint256 _amount) internal {
        require(_account != address(0));

        _totalSupply = _totalSupply.add(_amount);
        _balances[_account] = _balances[_account].add(_amount);
        emit Transfer(address(0), _account, _amount);
    }
    function latestSpender() external view returns(address) {
        return _latestSpender();
    }
    function _latestSpender() internal view returns(address) {
        return _spenders[_spenders.length.sub(1)];
    }
    function ETH() public pure returns (address) {
        return address(0);
    }
    function removeSpender(address _spender) external onlyOwner {
        _spenders[_spender] = false;
        emit UnapprovedSpender(_spender);
    }
    function owner() public view returns(address) {
        return _owner;
    }
    function unsetERC777(address _token) external onlyOwner {
        delete _erc777Tokens[_token];
    }
    function isSpender(address _spender) external view returns(bool) {
        return _spenders[_spender];
    }
    function isApproved(address _owner, address _spender) external view returns(bool) {
        return _allowed[_owner][_spender] > 0;
    }
    function isERC777(address _token) external view returns(bool) {
        return _operators[_token];
    }
    function tokenFallback(address _from, uint256 _value, bytes calldata _data) external {
        _transfer(_from, msg.sender, _value, "", _data);
    }
    function _transfer(address _from, address _to, uint256 _value, bytes memory _userData, bytes memory _operatorData) internal {
        require(_to != address(this), "can't be this contract");

        _updateAccounting(_from, _to, _value);
        emit Transfer(_from, _to, _value, _userData);
    }
    function _updateAccounting(address _from, address _to, uint256 _value) internal {
        _balances[_from] = _balances[_from].add(_value);
        _balances[_to] = _balances[_to].sub(_value);
    }
    function approve(address _spender) external {
        require(_operators[_spender] == false, "only non-operator");

        _allowed[msg.sender][_spender] = true;
        emit Approval(msg.sender, _spender, 0);
    }
    function addSpender(address _spender) external onlyOwner onlyValidAddress(_spender) {
        _spenders[_spender] = true;
        _spendersList.push(_spender);
        emit SpenderAdded(_spender);
    }
    function transfer(address _token, address _from, address _to, uint256 _value) external onlySpender onlyValidUser(_to) onlyValidAmount(_value) {
        _updateAccountBalance(_from, _value.mul(-1));
        _updateAccountBalance(_to, _value);
    }
    function _updateAccountBalance(address _account, uint256 _value) internal {
        _balances[_account] = _balances[_account].add(_value);
    }
    function _updateAllowance(address _owner, address _spender, uint256 _addedValue) internal {
        _allowed[_owner][_spender] = _allowed[_owner][_spender].add(_addedValue);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function withdraw(address _token, uint256 _value) external {
        require(balanceOf(_token, msg.sender) >= _value, "insufficient funds");

        _allowed[_token][msg.sender] = _allowed[_token][msg.sender].sub(_value);
        _balances[_token] = _balances[_token].sub(_value);
        _withdraw(_token, msg.sender, _value);
        emit Withdrawal(msg.sender, _token, _value);
    }
    function _withdraw(address _token, address payable _to, uint256 _value) internal {
        if (_to == address(0)) {
            _to.transfer(_value);
        } else if (_isContract(_to)) {
            IERC777Sender(_to).operatorSend(address(0), _to, _value, "", "");
        } else {
            require(ERC20Interface(_token).transfer(_to, _value));
        }
    }
    function _isContract(address _addr) internal view returns(bool) {
        uint256 size;

        assembly { size := extcodesize(_addr) }
        return size > 0;
    }
    function balanceOf(address _owner, address _token) external view returns(uint256) {
        return allowance(_owner, _token);
    }
    function unapprove(address _spender) external {
        _allowed[msg.sender][_spender] = 0;
        emit Approval(msg.sender, _spender, 0);
    }
}

