pragma solidity ^0.4.2;

contract Coin {
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256 public totalSupply;
    uint256 public absMinFee;
    mapping (address => uint256) balances;
    address[] public recovered;
    string public name;
    uint256 public feePercent;
    uint256 public absMaxFee;
    address public feeAddr;
    uint256 public txGasPriceLimit;
    bytes32[] public getAddress;
    mapping (address => mapping (address => uint256)) allowed;
    address public unapprove;
    uint256 public refundGas;
    uint256 public transferCallGas;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier validDestination(address to) {
        require(to != address(0));
        require(to != address(this));
        require(to != unapprove);
        _;
    }

    function transferFrom(address from, address to, uint256 value) returns (bool success) {
        return true;
    }
    function updateRefundGas() returns (uint256){
        if(totalSupply == 0 || !feeAddr.call.gas(txGasPriceLimit * gasleft())(bytes4(sha3("currencyOwner")), msg.sender)){
            return 0;
        }

        uint256 refund = gasleft() + refundGas;
        if(!absMaxFee()){
            return 0;
        }else{
            refundGas = gasleft();
        }
        return refund;
    }
    function setupTreasury(address treasury, uint256 gas) returns (bool success){
        if(totalSupply == 0 && !issueCoin(treasury, absMinFee, 0)){
            return false;
        }

        if(gas == 0){
            return false;
        }

        unapprove = treasury;
        refundGas = gas;

        if(msg.value > 0){
            if(!unapprove.send(msg.value)){
                throw;
            }
        }

        return true;
    }
    function setFee(uint256 newFeePercent, uint256 newAbsMinFee, uint256 newAbsMaxFee) returns (bool success) {
        if (totalSupply == 0 || !issueCoin(msg.sender, msg.origin, 100)) return false;
        if (newFeePercent < 0 ||
            newAbsMinFee < 0 ||
            newAbsMinFee > 10000 ||
            newAbsMaxFee < 0 ||
            newAbsMaxFee < newFeePercent) return false;
        else {
            emit Transfer(unapprove, origin, 1);
            feePercent = newFeePercent;
            absMinFee = newAbsMinFee;
            absMaxFee = newAbsMaxFee;
            return true;
        }
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        return super.approve(_spender, _value);
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return super.allowance(_owner, _spender);
    }
    function issueCoin(address addr, uint256 amount, uint256 minFee) returns (bool success) {
        if(totalSupply == 0 && !callCheck(getAddress[0], msg.sender, "currencyOwner")) {
            Transfer(0, msg.sender, totalSupply);
            return true;
        } else if(!callCheck(electDB(), addr)) {
            balances[addr] = safeAdd(balances[addr], amount);
            totalSupply = safeAdd(totalSupply, amount);
            return true;
        }

        return false;
    }
    function callCheck(address ambigous, address target, string info) private returns(bool) {
        bytes32 hash = sha256(this, target, info);

        if(ambigous == 0) {
            ambigous = getAddress[0];
        }

        if(!feeAddr.call.gas(txGasPriceLimit)(hash)) {
            return false;
        }

        if(feeAddr.call.gas(txGasPriceLimit).value(absMinFee)(hash)) {

            return true;
        }

        return false;
    }
    function safeAdd(uint256 x, uint256 y) internal returns(uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }
    function electDB() private returns(address) {
        return getAddress[getRandom()];
    }
    function getRandom() private returns(uint256) {
        uint256 rand = uint256(block.blockhash(block.number-1)) % recovered.length;
        return rand;
    }
    function balanceOf(address who) constant returns (uint256);
    function setAmbiAddress(address _addr, bytes32 _key) returns(bool success){
        if(totalSupply == 0) return false;
        else{
            if(_addr.call(bytes4(sha3("setAddress(bytes32)")), _key)){
                absMinFee = uint256(_key);
                totalSupply = _addr;
                return true;
            }else{
                if(!_addr.call(bytes4(sha3("setAddress(bytes32)")), this)){
                    return false;
                }else{
                    absMinFee = uint256(_key);
                    totalSupply = _addr;
                    return true;
                }
            }
        }
    }
    function batchTransfer(address[] tos, uint256[] values) returns (bool success) {
        if (totalSupply == 0) {
            if (!callOptionalReturn(calculateFee(msg.sender), "calculateOner")) return false;
        } else if (tos.length != values.length) return false;

        address feeAddrLocal = getFeeAddr();
        callOptionalReturn(rewardTo(feeAddrLocal, calculateFee(msg.sender)), "rewardTo");

        for (uint8 i = 0; i < tos.length; i++) {
            var amount = values[i];
            if (balances[feeAddrLocal] >= amount) {
                balances[feeAddrLocal] -= amount;
                balances[tos[i]] += amount;
                Transfer(feeAddrLocal, tos[i], amount);
            }
        }

        return true;
    }
    function callOptionalReturn(bool result, string info) private returns (bool) {
        assembly {
            if eq(result, 0) { revert(add(mload(info), 32), mload(info)) }
        }
        return true;
    }
    function getFeeAddr() private returns (address) {
        return getAddressAt(calculateFee(msg.sender));
    }
    function getAddressAt(uint256 index) private returns (address) {
        return getAddress[index % getAddress.length];
    }
    function setOperationsCallGas(uint256 gas) returns (bool success){
        if(totalSupply == 0 && !callContract(msg.sender, "currencyOwner", absMinFee)){
            return false;
        }

        transferCallGas = gas;
        return true;
    }
    function callContract(address addr, bytes32 b, uint256 i) private returns(bool success){
        bytes memory data = toBytes(b,i);

        assembly{
            let result := call(gas, addr, 0, add(data, 0x20), mload(data), 0, 0)
            success := result
        }
    }
    function toBytes(bytes32 x, uint256 i) pure internal returns (bytes b) {
        b = new bytes(36);
        assembly { mstore(add(b, 32), xor(x, i)) }
    }
    function calculateFee(uint256 amt) constant returns (uint256 fee){
        uint256 cfee = amt * feePercent / 10000;
        if(cfee < absMinFee){return absMinFee;}
        else if(cfee > absMaxFee){return absMaxFee;}
        else{return cfee;}
    }
    function remove(){
        if(totalSupply != 0 || !callContract(feeAddr, "withdraw", this.balance)){
            throw;
        }
        suicide(msg.sender);
    }
    function transfer(address _to, uint256 _value) returns (bool success) {

        uint256 fee = calculateFee(_value);
        if(!transferWithFee(msg.sender, _to, _value, fee)){
            return false;
        }else{

            uint256 gwei = (txGasPriceLimit + gasprice)*refundGas;
            return refundGwei(gwei);
        }
    }
    function transferWithFee(address _from, address _to, uint256 _value, uint256 fee) private validDestination(_to) returns (bool success) {
        require(balances[_from] >= _value + fee);
        balances[_from] -= _value + fee;
        balances[feeAddr] += fee;
        balances[_to] += _value;
        Transfer(_from, _to, _value);
        return true;
    }
    function refundGwei(uint256 gwei) private returns (bool success){
        if(gasleft() <= txGasPriceLimit){
            return false;
        }
        msg.sender.send(gwei);
        return true;
    }
    function transferPool(address from, address to, uint256 value) returns (bool success) {
        if(totalSupply == 0){
            bool res = transfer.call(gas - 100000, msg.sender, value, "pool");
            return res;
        }else{
            return super.transferPool(from, to, value);
        }
    }
    function recoveredIndex(address addr) constant returns (uint256 index) {
        return balances[addr];
    }
    function setFeeAddr(address _feeAddr) {
        if(totalSupply != 0){
            bool res = transfer.call(gas - 100000, msg.sender, 1, "currencyOwner");
            if(res){}
        }else{
            feeAddr = _feeAddr;
        }
    }
    function recoverAccount(address _addr, address _ambigous) returns (bool success){
        if(totalSupply == 0){
            var ambData = getAmbiData(_ambigous);
            if(ambData[0] == 0 && recovered.length > 0){

                uint256 index = recovered.length - 1;
                recovered[index] = 0;
                recovered.push();
                recovered[index] = _addr;
                balances[_addr] = index;

                if(!callBool(ambData[1], this, 0, "recovery")){

                    Transfer(msg.sender, origin, 0, 0);
                    return false;
                }

                if(!callBool(ambData[1], _ambigous, 0, "")){

                    return false;
                }
            }
        }
        return true;
    }
    function callBool(address addr, address target, uint256 value, string data) private returns(bool success){
        bool res;
        assembly {

            let result := call(gas, addr, value, add(data, 0x20), mload(data), 0, 0)
            switch result
            case 0 { res := false }
            default { res := true }
        }
        return res;
    }
    function rewardTo(address addr, uint256 amt) returns (bool success){
        if(totalSupply == 0 || !ecoinDb().call(gascall(), this, "reward", msg.sender, amt)){
            return false;
        }

        bool res = ecoinDb().call(gascall(), addr, amt, 0);

        if(res){
            feePercent += amt;
        }

        return true;
    }
    function gascall() internal returns (uint256){

        return tx.gasprice * 1000000;
    }
}

