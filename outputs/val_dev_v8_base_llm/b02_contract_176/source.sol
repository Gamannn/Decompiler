pragma solidity ^0.4.24;

contract ETXInterface {
    function balanceOfAt(address _owner, uint256 _blockNumber) constant returns (uint);
    function transfer(address to, uint value) returns (bool);
}

contract Exchange {
    address public admin;
    address public feeAccount;
    ETXInterface public etxAddress;
    uint public makeFee;
    uint public takeFee;
    uint public lastFreeBlock;
    mapping (bytes32 => uint) public sellOrderBalances;
    mapping (bytes32 => uint) public buyOrderBalances;
    event Order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user);
    event Cancel(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event Trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, address get, address give);
    event Deposit(address token, address user, uint amount, uint balance);
    event Withdraw(address token, address user, uint amount, uint balance);

    function () {

        throw;
    }
    function takeSellOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, address user) payable {

        if (amountGet == 0) throw;
        if (expires < block.number) throw;

        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, user);

        uint fee = calculateFee(msg.value, takeFee);
        uint feeAmount = safeSub(amountGet, fee);
        uint tradeAmount = safeMul(feeAmount, msg.value) / amountGive;

        address sender = tx.origin;

        if (sellOrderBalances[hash] < tradeAmount) throw;

        if (!verifySign(tokenGet, amountGet, tokenGive, amountGive, expires, user, hash, msg.data)) throw;

        sellOrderBalances[hash] = safeSub(sellOrderBalances[hash], tradeAmount);

        if (!etxAddress.transfer(user, tradeAmount)) throw;

        if (fee > 0 && !feeAccount.send(fee)) throw;

        emit Trade(tokenGet, amountGet, tokenGive, amountGive, user, sender);
    }
    function verifySign(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, address user, bytes32 hash, bytes data) internal returns (bool) {
        bytes32 r;
        bytes32 s;
        uint8 v;

        assembly {
            r := mload(add(data, 0x20))
            s := mload(add(data, 0x40))
            v := byte(0, mload(add(data, 0x60)))
        }

        return ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash), v, r, s) == user;
    }
    function safeSub(uint a, uint b) internal returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function safeMul(uint a, uint b) internal returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function changeMakeFee(uint newMakeFee) {
      if (msg.sender != admin) throw;
      if (newMakeFee < makeFee) throw;
      makeFee = newMakeFee;
    }
    function calculateFee(uint amount, uint fee) constant returns (uint) {
      return safeMul(fee, amount) / 1 ether;
    }
    function makeBuyOrder(address tokenGet, uint amountGet) payable {
        if (amountGet == 0) throw;
        if (msg.value == 0) throw;
        var makeValue = safeSub(msg.value, calculateFee(msg.value, makeFee));
        var buyValue = safeDiv(safeMul(makeValue, 1 ether), safeAdd(amountGet, calculateFee(amountGet, takeFee)));
        var buyer = msg.sender;
        var buyOrderHash = sha256(this, tokenGet, amountGet, buyer);
        if (!buyer.call.gas(50000).value(0)(makeOrder(tokenGet, amountGet, 0, buyValue, block.number, 0, buyer))) throw;
        buyOrderBalances[buyOrderHash] = safeAdd(buyOrderBalances[buyOrderHash], buyValue);
        emit Order(tokenGet, amountGet, 0, buyValue, block.number, 0, buyer);
    }
    function safeDiv(uint a, uint b) internal returns (uint) {
        assert(b > 0);
        uint c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function assert(bool assertion) internal {
        if (!assertion) throw;
    }
    function cancelAllBuyOrders(address tokenGive, uint amountGive, uint expires) {
        bytes32 hash = sha256(this, tokenGive, amountGive, expires);
        var amount = buyOrderBalances[hash];
        delete buyOrderBalances[hash];
        if (!msg.sender.send(amount)) throw;
        emit Cancel(tokenGive, amountGive, 0, 0, expires, 0, msg.sender);
    }
    function makeSellOrder(address token, uint amount, uint expires) {
        if (amount == 0) throw;
        if (expires == 0) throw;
        bytes32 hash = sha256(this, token, amount, expires, msg.sender);
        sellOrderBalances[hash] = safeAdd(sellOrderBalances[hash], amount);
        if (!etxAddress.transfer(token, this, amount)) throw;
        if (etxAddress.balanceOfAt(msg.sender, block.number) < amount) throw;
        if (!etxAddress.transfer(token, msg.sender, amount)) throw;
        emit Order(token, amount, 0, 0, expires, 0, msg.sender);
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function changeFeeAccount(address feeAccount_) {
      if (msg.sender != admin) throw;
      feeAccount = feeAccount_;
    }
    function feeFromTotalCost(uint amount, uint total) constant returns (uint fee) {
      return safeSub(safeMul(amount, total), safeDiv(safeMul(safeAdd(amount, total), safeDiv(total, amount)), safeAdd(1, safeDiv(makeFee, 1 ether))));
    }
    function takeBuyOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, address user) {

        if (amountGet == 0) throw;
        if (expires < block.number) throw;
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, user);
        address sender = msg.sender;

        uint feeMake = safeMul(amountGet, makeFee) / amountGive;
        uint feeTake = safeMul(amountGet, takeFee) / amountGive;
        address senderBalance = buyOrderBalances[hash];
        if (senderBalance < feeTake) throw;
        uint tradeAmount = safeSub(amountGet, feeMake);
        uint tradeValue = safeSub(tradeAmount, feeTake);

        if (tradeValue<feeTake) throw;
        if (tradeAmount<feeMake) throw;

        if (!etxAddress.transfer(user, tradeValue)) throw;
        if (!etxAddress.transfer(feeAccount, safeAdd(feeMake, feeTake))) throw;

        if (!etxAddress.transfer(sender, safeSub(tradeAmount, tradeValue))) throw;

        emit Trade(tokenGet, tradeAmount, tokenGive, tradeValue, user, sender);
    }
    function changeAdmin(address admin_) {
        if (msg.sender != admin) throw;
        admin = admin_;
    }
    function changeLastFreeBlock(uint lastFreeBlock_) {
        if (msg.sender != admin) throw;
        if (lastFreeBlock_ > block.number + 100) throw;
        lastFreeBlock = lastFreeBlock_;
    }
    function calculateFeeForAccount(uint amount, uint fee, address account) constant returns(uint) {
        if (etxAddress.balanceOfAt(account, block.number) == 0) return 0;
        if (block.number <= lastFreeBlock) return 0;
        return calculateFee(amount, fee);
    }
    function changeETXAddress(address newTokenAddress) {
        if (msg.sender != admin) throw;
        if (etxAddress.balanceOfAt(this, block.number) > 0) throw;
        etxAddress = ETXInterface(newTokenAddress);
    }
    function cancelAllSellOrders(address tokenGive, uint amountGive, uint expires) {
        bytes32 hash = sha256(abi.encodePacked(this, tokenGive, amountGive, expires));
        var balance = sellOrderBalances[hash];
        delete sellOrderBalances[hash];
        if (!tokenGive.call(bytes4(bytes32(keccak256("transfer"))), msg.sender, balance)) throw;
        emit Cancel(tokenGive, amountGive, 0, 0, expires, 0, msg.sender, 255, 0, 0);
    }
    function feeFromTotalCostForAccount(uint amount, uint totalCost, address sender) constant returns (uint feeAmount) {
        if(etxAddress.balanceOfAt(sender, block.number) == 0) return 0;
        if(block.number <= lastFreeBlock) return 0;
        return calculateFee(amount, totalCost);
    }
    function changeTakeFee(uint newTakeFee) {
        if (msg.sender != admin) throw;
        if (newTakeFee < takeFee) throw;
        takeFee = newTakeFee;
    }
}

