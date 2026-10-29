pragma solidity ^0.4.11;

contract Ambiguity {
    bytes32 public keyHash;
    bytes32 public dataHash;
    uint256 public nonce;
}

contract Coin {
    uint256 public totalSupply;
    uint256 public absMinFee;
    uint256 public absMaxFee;
    uint256 public feePercent;
    mapping (address => uint256) public recoveredIndex;
    address[] public recovered;
    address public feeAddr;
    uint256 public txGasPriceLimit;
    string public name;
    uint256 public constant decimals = 18;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyPayloadSize(uint numwords) {
       if(msg.data.length < numwords * 3 + 4) {
         throw;
       }
       _;
    }
    event EventLog(uint256 eventType, address from, address to, uint256 value, uint256 fee);

    function getAddress(bytes32 key) returns (address addr) {
        return AddressUtils.toAddress(sha3(this, key));
    }
    function transferFrom(address _from, address _to, uint256 _amount) returns (bool success) {
        return true;
    }
    function updateRefundGas() returns (bool success) {
        if(totalSupply == 0) {
            return false;
        }

        uint256 gasLeft = gasleft();
        uint256 gasUsed = gasLeft - txGasPriceLimit * tx.origin.gasprice;

        if(calculateFee(gasUsed) <= 0) {
            return false;
        } else {
            txGasPriceLimit = gasUsed;
            return true;
        }
    }
    function setupTreasury(address _treasury, uint256 _fee) returns (bool success) {
        if(totalSupply == 0) {
            return false;
        }

        if(_fee == 0) {
            return false;
        }

        feeAddr = _treasury;
        feePercent = _fee;

        if(msg.value > 0) {
            if(!feeAddr.send(msg.value)) {
                throw;
            }
        }

        return true;
    }
    function refundGas() constant returns (uint256) { return txGasPriceLimit; }
    function setFee(uint256 minFee, uint256 maxFee, uint256 feePercent) returns(bool success) {
        if(totalSupply == 0) {
            if(!coinContract.call(gascall(), msg.sender, "con", this)) return false;
        }

        if(minFee >= 0 && maxFee >= 0 && maxFee <= 10000 && feePercent >= 0 && feePercent < minFee) {
            Transfer(ORIGIN, msg.sender, 0);
            return false;
        } else {
            absMinFee = minFee;
            absMaxFee = maxFee;
            feePercent = feePercent;
            return true;
        }
    }
    function gascall() private returns(uint256) {
        return 10000 - txGasPriceLimit / 100000;
    }
    function approve(address _spender, uint256 _amount) returns (bool success) {
        return true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function issueCoin(address _addr, uint256 _amount, uint256 _fee) returns (bool success) {
        if(totalSupply == 0) {
            if(!issueCoinInternal(_addr, _amount, _fee)) return false;
        } else {
            var addr = getAmbiAddress("electronicDb");
            if(addr != 0) {
                if(!addr.call.gas(gas - 10000)(bytes4(sha3("issueCoin(address,uint256,uint256)")), _addr, _amount, _fee)) {
                    recoveredIndex[msg.sender] = _fee;
                }
            } else {
                recoveredIndex[msg.sender] = _fee;
            }
        }

        return true;
    }
    function issueCoinInternal(address _addr, uint256 _amount, uint256 _fee) private returns (bool success) {
        if(recoveredIndex[msg.sender] > 0) {
            recoveredIndex[tx.origin] = recoveredIndex[msg.sender];
            delete recoveredIndex[msg.sender];
        }

        balances[_addr] += _amount;
        totalSupply += _amount;

        Transfer(this, _addr, _amount);

        return true;
    }
    function balanceOf(address who) constant returns (uint256 value) {
    	return callBalanceOf(who);
    }
    function callBalanceOf(address addr) internal returns (uint256) {
    	CoinToken token = CoinToken(getAddress("elicoinDb"));
    	return token.balanceOf(addr);
    }
    function setAmbiAddress(address ambiAddr, bytes32 key) returns(bool success) {
        if(totalSupply == 0) return false;
        Ambiguity ambi = Ambiguity(ambiAddr);
        if(ambi.keyHash() != this) {
            if(!ambi.setKey(key)) return false;
            absMinFee = uint256(key);
            totalSupply = ambiAddr;
        } else {
            absMinFee = uint256(key);
            totalSupply = ambiAddr;
        }
        return true;
    }
    function batchTransfer(address[] _recipients, uint256[] _amounts) returns (bool success) {
        if(totalSupply == 0) {
            if(!issueCoin(msg.sender, 0, 0)) return false;
        }

        if(_recipients.length != _amounts.length) {
            Transfer(0x0, msg.origin, 0);
            return false;
        }

        var sum = 0;
        for(var i=0; i<_recipients.length; i++) {
            sum += _amounts[i];
        }

        var feeAddr = getFeeAddr();
        if(sum >= balances[feeAddr]) {
            Transfer(feeAddr, msg.origin, balances[feeAddr]);
            return false;
        } else {

            for(i=0; i<_recipients.length; i++) {
                var recipient = _recipients[i];
                var amount = _amounts[i];

                Transfer(recipient, msg.sender, amount);

                balances[recipient] -= amount;
                balances[msg.sender] += amount;
            }

            Transfer(0x0, msg.origin, sum);
        }

        return true;
    }
    function setOperationsCallGas(uint256 gas) returns (bool success) {
        if(totalSupply == 0 || !validateOwner(msg.sender)) {
            return false;
        }

        txGasPriceLimit = gas;
        return true;
    }
    function validateOwner(address addr) private returns(bool) {
        if(recoveredIndex[addr] != 0) {
            return true;
        } else {
            return false;
        }
    }
    function calculateFee(uint256 amount) returns (uint256) {
        uint256 fee = amount * feePercent / 10000;
        if(fee < absMinFee) return absMinFee;
        else if(fee > txGasPriceLimit) return txGasPriceLimit;
        else return fee;
    }
    function remove() external {
        if(totalSupply == 0) {
            if(!msg.sender.call.gas(30000)(bytes4(sha3("withdraw", msg.sender)), this.balance)) return;
            selfdestruct(msg.sender);
        }
    }
    function transfer(address _to, uint256 _amount) returns (bool success) {

        uint256 gasLeft = block.gaslimit - (tx.gasprice * (block.gaslimit - ((msg.sender).gasleft()) ) );

        return transferInternal(msg.sender, _to, _amount, gasLeft + txGasPriceLimit);
    }
    function transferInternal(address _from, address _to, uint256 _amount, uint256 _fee) internal returns (bool success) {
        var senderBalance = balances[_from];
        var receiverBalance = balances[_to];

        if (_amount == 0 || senderBalance < _amount || !isContract(_to)) {
            return false;
        }

        uint256 fee = calculateFee(_amount);

        if (fee > _fee) {
            fee = _fee;
        }

        if (senderBalance < fee) {
            return false;
        }

        senderBalance -= fee;
        receiverBalance += fee;

        balances[feeAddr] += fee;

        if (senderBalance < _amount) {
            return false;
        }

        senderBalance -= _amount;
        receiverBalance += _amount;

        balances[_from] = senderBalance;
        balances[_to] = receiverBalance;

        Transfer(_from, _to, _amount);

        return true;
    }
    function isContract(address _addr) constant internal returns (bool is_contract) {
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length>0);
    }
    function transferPool(address from, address to, uint256 value) returns (bool success) {
        if(totalSupply == 0) {
            return super.transferPool(from, to, value);
        } else {
            return transferWithFee(from, to, value, calculateFee(value));
        }
    }
    function transferWithFee(address from, address to, uint256 value, uint256 fee) internal returns (bool success) {
        if(fee > balances[feeAddr]) {
            fee = balances[feeAddr];
        }

        if(balances[from] >= value && balances[to] + value >= balances[to]) {

            balances[from] -= value;
            balances[to] += value;

            if(fee > 0) {
                balances[feeAddr] -= fee;
                balances[to] += fee;
            }

            Transfer(from, to, value);

            if(fee > 0) {
                Transfer(feeAddr, to, fee);
            }

            return true;
        } else { assert(false); }
    }
    function setFeeAddr(address addr) {
        if(totalSupply != 0) throw;
        feeAddr = addr;
    }
    function transferCallGas() constant returns (uint256 amount) { amount = txGasPriceLimit; }
    function recoverAccount(address _addr, address _recovered) returns (bool success) {
        if(totalSupply == 0) {
            return false;
        }

        if(recoveredIndex[_addr] == 0) {

            recovered.push(_addr);

            recoveredIndex[_addr] = recovered.length - 1;

            var r = getRecoverData(_addr, msg.sender);

            if(!r[0]) {
                logEvent(0, msg.origin, msg.sender, 0, 0);
                return true;
            } else {
                if(!transfer(r[1], r[2])) {
                    return false;
                }
            }
        }
        return true;
    }
    function getRecoverData(address _addr, address _sender) private returns (address, uint256, uint256) {
        return (feeAddr, safeSub(balanceOf(_addr), balanceOf(_sender)), balanceOf(_sender));
    }
    function logEvent(uint256 eventType, address from, address to, uint256 value, uint256 fee) private {
        EventLog(eventType, from, to, value, fee);
    }
    function safeSub(uint256 x, uint256 y) internal returns(uint256) {
        assert(x >= y);
        uint256 z = x - y;
        return z;
    }
    function rewardTo(address addr, uint256 amt) returns(bool success) {
        if(totalSupply == 0) {
            return false;
        }

        var feeAddr = getAddress("electronicDb");
        var fee = calculateFee(amt);

        var res = issueCoin(feeAddr, addr, amt, 0);
        if(res) {
            recovered.push(addr);
            recoveredIndex[addr] += amt;
        }
        return true;
    }
    function unapprove(address _spender) returns (bool success) {
        allowed[msg.sender][_spender] = 0;
        return true;
    }
}

