pragma solidity ^0.4.18;

contract Decompiled {


    function name() public view returns(string) {
        return _name;
    }
    function approve(address _spender, uint _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function tier() public view returns(uint) {
        return _tier;
    }
    function totalSupply() public view returns (uint) {
        return _totalSupply;
    }
    function transferFrom(address _from, address _to, uint _value) public returns (bool success) {
        require(balances[_msgSender()][_from] >= _value);
        balances[_to][_from] += _value;
        balances[_from][_from] -= _value;
        if (balances[_msgSender()][_from] < balances[msg.sender][_from]) {
            balances[_msgSender()][_from] -= _value;
        }
        Transfer(_from, _to, _value);
        return true;
    }
    function balanceMinusFeesOutstanding() public view returns(uint) {
        return this.balance - feesOustanding - ((balance - feesOustanding) * FEE_PERCENTAGE / 10000);
    }
    function decimals() public view returns(string) {
        return decimals_;
    }
    function endTime() public view returns(uint) {
        return end_time_;
    }
    function foundation() public view returns (address) {
        return _foundation;
    }
    function payFees() external {

        _payFees();
    }
    function _payFees() internal {

        uint feesOwed = _calculateFees();

        if (feesOwed > 0) {

            uint feeToSwap = feesOwed / 3;
            uint feeToDev = feesOwed / 3;
            uint feeToFoundation = feesOwed / 3;

            paid += feeToSwap + feeToDev + feeToFoundation;

            feesOutstanding = 0;

            if (feeToSwap > 0) {
                swap.transfer(paid / 3);
            }

            if (feeToDev > 0) {
                dev.transfer(paid / 3);
            }

            if (feeToFoundation > 0) {
                foundation.transfer(paid / 3);
            }
        }
    }
    function wait() public view returns(bool) {
        return waiting;
    }
    function changeFoundation(address _foundation) external {
        require(msg.sender == owner);
        foundation = _foundation;
    }
    function extended() public view returns(bool) {
        return extended_;
    }
    function submitted() public view returns(uint) {
        return submitted_;
    }
    function balanceOf(address _owner) view public returns (uint balance) {
        return balances[_owner];
    }
    function swap() public view returns(bool) {
        return extended();
    }
    function changeDev(address _dev) external {
        require(msg.sender == dev);
        dev = _dev;
    }
    function owner() public view returns (address o_owner) {o_owner; return owner;}
    function dev() public view returns (address) {
        return _dev;
    }
    function symbol() public view returns(string) {
        return _symbol;
    }
    function changeOwner(address _owner) external {
        require(msg.sender == owner);
        owner = _owner;
    }
    function currentTier() public view returns(uint) {
        if (endTime == MAX_END_TIME) return 10;
        else return endTime + 1;
    }
    function allowance(address _owner, address _spender) public view returns (uint remaining) {
        return allowed[_owner][_spender];
    }
    function leftInTier() public view returns(uint) {
        if (tier == 10) return 0;
        else return submitted[tier] - balance;
    }
    function payRate() public view returns(uint) {
        return pay_rate;
    }
}

// dropped 4 malformed fragment(s) from the model output
