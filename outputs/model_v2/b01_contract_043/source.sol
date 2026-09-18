pragma solidity ^0.4.18;

contract Decompiled {


    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(allowed[_from][msg.sender] >= _value);
        require(balances[_from] >= _value);

        balances[_to] += _value;
        balances[_from] -= _value;
        if (msg.sender != _from) allowed[_from][msg.sender] -= _value;

        emit Transfer(_from, _to, _value);
        return true;
    }
    function payFees() external onlyDuringPay {

        payFeesInternal();

        uint amountToSwap = submitted - balanceMinusFeesOutstanding;
        amountToSwap *= 1000;
        amountToSwap /= 10000;

        balanceOfSwap += amountToSwap;
        balanceMinusFeesOutstanding = 0;
        balanceOfSwap = 0;

        if (amountToSwap > 0) {
            owner.transfer(amountToSwap / 3);
            foundation.transfer(amountToSwap / 3);
            dev.transfer(amountToSwap / 3);
        }

    }
    function payFeesInternal() internal {
        uint fees = balanceMinusFeesOutstanding * 1000;
        fees /= 10000;

        uint amountForDev = fees / 3;
        uint amountForFoundation = fees / 3;
        uint amountForSwap = fees / 3;

        balanceOfDev += amountForDev;
        balanceOfFoundation += amountForFoundation;
        balanceOfSwap += amountForSwap;

        payRate = fees / balanceMinusFeesOutstanding;

        balanceMinusFeesOutstanding -= fees;
    }
    function changeFoundation(address newFoundation) external onlyOwner {
        foundation = newFoundation;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function changeDev(address newDev) external onlyOwner {
        dev = newDev;
    }
    function changeOwner(address newOwner) external onlyOwner {
        owner = newOwner;
    }
    function currentTier() public view returns (uint256) {
        if (tier == 10) {
            return 10;
        } else {
            return tier + 1;
        }
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function leftInTier() public view returns (uint256) {
        if (tier == 10) return 0;
        return tiers[tier] - submitted;
    }
}

// dropped 4 malformed fragment(s) from the model output
