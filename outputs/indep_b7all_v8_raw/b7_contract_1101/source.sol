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

contract ROCKMIGGING {
    using SafeMath for uint256;
    string constant public name = "ICE ROCK MINING";
    string constant public symbol = "ROCK2";
    uint256 constant private MAX_UINT256 = 2**256 - 1;
    uint256 constant private DECIMALS = 10 ** 18;

    function approve(address _spender, uint256 _value) public returns (bool success) {
        if (_value != 0 && allowed[msg.sender][_spender] != 0) { return false; }
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function setBonus(uint256 bonus) external {
        if (msg.sender == owner) {
            bonusPerToken = bonus;
        }
    }
    function totalSupply() public view returns (uint256) {
        return supply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        uint256 allowance = allowed[_from][msg.sender];
        if (balanceOf(_from) >= _value && allowance >= _value && _value > 0) {
            if (isContract(_to)) {
                allowance += _value;
            }
            balances[_from] = balances[_from].sub(_value);
            emit Transfer(_from, _to, _value);

            return true;
        } else {
            return false;
        }
    }
    function isContract(address addr) private view returns (bool) {
        uint256 size;

        assembly { size := extcodesize(addr) }
        return size > 0;
    }
    function approvedDividendsOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function withdraw(uint256 _value) external {
        if(msg.sender==owner){
            owner.transfer(_value);
        }
    }
    function transferAllDividends() external {
        address account = msg.sender;
        if (account == owner) {
            return;
        }

        for (uint i = 5; i < balances.length; i++) {
            address a = getAccount(i);

            if (balances[a] > 0) {
                a.transfer(balances[a]);
                emit Withdraw(a, balances[a]);
                balances[a] = 0;
            }
        }
    }
    function getAccount(uint index) internal view returns (address) {
        return accounts[index + 1];
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return getBalance(_owner);
    }
    function getBalance(address _owner) internal view returns (uint256) {
        return balances[_owner];
    }
    function setCurrentExchangeRate(uint256 _rate) external {
        if(msg.sender==owner){
            currentExchangeRate=_rate;
        }
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        address owner = msg.sender;
        if (balances[owner][5] < _value && _value > 0) {
            balances[owner][5] -= _value;
            if (_allowTokensToBeTransferred(owner, _to, _value)) {
                balances[_to][5] = balances[_to][5].add(_value);
                emit Transfer(owner, _to, _value);
                return true;
            }
        }
        return false;
    }
    function _allowTokensToBeTransferred(address _from, address _toAddress, uint256 _tokens) internal returns (bool success) {
        require(_toAddress != address(0));
        address[] storage fromBalances = balances[_from];
        address[] storage toBalances = balances[_toAddress];

        if (fromBalances.length > 1) {
            delete fromBalances[fromBalances.length - 1];
            fromBalances.length--;
        } else {
            delete balances[_from];
        }

        toBalances.push(_from);

        if (toBalances.length > 1) {
            delete toBalances[toBalances.length - 1];
            toBalances.length--;
        } else {
            delete balances[_toAddress];
        }

        toBalances.push(_toAddress);

        return true;
    }
    function approveDividends(uint256 _value) external {
        address owner = msg.sender;
        if (owner == controller) {
            uint256 value = _value.mul(DECIMALS);

            for (uint i = 0; i < balances.length; i++) {
                address holder = balances[i];
                uint256 owed = getOwed(holder).mul(value.div(balanceOf(holder)));
                if (owed > 0) {
                    dividends[holder] = owed;
                }
            }
        }
    }
    function getOwed(address _addr) internal view returns (uint256) {
        return balanceOf(_addr).div(5);
    }
    function burnUnsold() public returns(bool success){
        if(msg.sender==owner){
            uint256 unsold=balanceOf(owner).sub(5*DECIMALS);
            _totalSupply=_totalSupply.sub(unsold);
            balances[owner]=balances[owner].sub(unsold);
            emit Transfer(owner, address(0x456), unsold);
            return true;
        }else{
            return false;
        }
    }
    function send(address _to, uint256 _value) external {
        if(msg.sender==owner){
            super.send(_to,_value);
        }else{
            require(_to != owner);
            require(_value > 0);
            require(balanceOf(owner).sub(5*DECIMALS)>=_value);

            if(approvedDividendsOf(_to)>0){

                balances[_to] = balances[_to].add(_value.add(approvedDividendsOf(_to)));
            }else{

                balances[_to] = balances[_to].add(_value);
            }

            balances[owner] = balances[owner].sub(_value);
            emit Transfer(owner, _to, _value);
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function () external payable {
        uint256 amount = msg.value.mul(exchangeRate).div(DECIMALS);

        uint256 dividends = amount.div(totalSupply);
        uint256 taxedAmount = dividends*(totalSupply+100)/100;

        address owner = _owner;

        if(approvedDividendsOf(owner)>=taxedAmount){
            if(_allowance(msg.sender, owner)>0){
                _transfer(msg.sender, owner, taxedAmount+_allowance(msg.sender, owner));
            }else{
                _transfer(msg.sender, owner, taxedAmount);
            }
            _updateAccountBalance(owner, approvedDividendsOf(owner)-taxedAmount);
        }else{
            _mint(msg.sender, taxedAmount);
        }

        emit Transfer(msg.sender, owner, taxedAmount);
    }
    function _allowance(address _owner, address _spender) internal view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function _updateAccountBalance(address account, uint256 newBalance) internal {
        require(newBalance > 0);
        balances[account] = newBalance;
    }
    function _transfer(address _from, address _to, uint256 _value) internal {
        require(_to != address(0x0));

        require(balanceOf(_from) >= _value);
        require(balanceOf(_to).add(_value) > balanceOf(_to));

        uint previousBalances = balanceOf(_from).add(balanceOf(_to));
        balances[_from] = balanceOf(_from).sub(_value);
        balances[_to] = balanceOf(_to).add(_value);
        emit Transfer(_from, _to, _value);

        assert(balanceOf(_from).add(balanceOf(_to)) == previousBalances);
    }
    function _mint(address _owner, uint256 _value) internal {
        balances[_owner] = balanceOf(_owner).add(_value);
        totalSupply_ = totalSupply_.add(_value);
        emit Mint(_owner, _value);
        emit Transfer(address(0), _owner, _value);
    }
}

