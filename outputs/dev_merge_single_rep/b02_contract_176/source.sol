pragma solidity ^0.4.24;

contract ETXInterface {
    function balanceOf(address _owner) constant returns (uint256);
    function transfer(address to, uint256 value) returns (bool);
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
    function takeSellOrder(address tokenGet, uint amountGet, address tokenGive, address get) payable {
        if (amountGet == 0) throw;
        if (tokenGive == 0) throw;
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, sellOrderBalances[hash]);
        uint fee = calculateFee(msg.value, takeFee);
        uint feeAmount = safeSub(msg.value, fee);
        uint tradeAmount = safeMul(feeAmount, amountGet) / amountGive;
        address sender = tx.origin;
        if (sellOrderBalances[hash] < tradeAmount) throw;
        if (!makePayment(tokenGive, msg.sender, sender, feeAmount)) throw;
        if (!makePayment(tokenGet, get, sender, tradeAmount)) throw;
        emit Trade(tokenGet, tradeAmount, tokenGive, amountGive, get, sender);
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
    function makePayment(address token, address from, address to, uint amount) internal returns (bool) {
        if (token==0) {
            if (from != to) {
                if (!to.send(amount)) throw;
            }
            return true;
        } else {
            if (!etxAddress.transferFrom(from, to, amount)) throw;
            return true;
        }
    }
    function changeMakeFee(uint newMakeFee) {
      if (msg.sender != admin) throw;
      if (newMakeFee < makeFee) throw;
      makeFee = newMakeFee;
    }
    function calculateFee(uint amount, uint fee) constant returns(uint) {
        return safeMul(amount, fee) / 1 ether;
    }
    function makeBuyOrder(address tokenGet, uint amountGet) payable {
        if (amountGet == 0) throw;
        if (msg.value == 0) throw;
        var makeFeeAmount = safeSub(msg.value, safeMul(makeFee, msg.value));
        var orderHash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
        buyOrderBalances[orderHash] = safeAdd(buyOrderBalances[orderHash], msg.value);
        emit Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function cancelAllBuyOrders(address tokenGet, uint amountGet, uint nonce) {
        bytes32 hash = sha256(this, tokenGet, amountGet, 0, 0, nonce);
        var amount = buyOrderBalances[hash];
        delete buyOrderBalances[hash];
        msg.sender.transfer(amount);
        emit Cancel(tokenGet, amountGet, 0, 0, 0, nonce, msg.sender);
    }
    function makeSellOrder(address token, uint amount, uint expires) {

        if (amount == 0) throw;
        if (expires == 0) throw;

        bytes32 hash = sha256(this, token, amount, expires, now);
        sellOrderBalances[hash] = safeAdd(sellOrderBalances[hash], amount);

        if (!etxAddress.transfer(token, this, amount)) throw;
        if (amount > etxAddress.balanceOf(this)) throw;

        if (!etxAddress.transfer(token, msg.sender, amount)) throw;

        emit Order(token, amount, 0, 0, expires, now, msg.sender);
    }
    function changeFeeAccount(address feeAccount_) {
      if (msg.sender != admin) throw;
      feeAccount = feeAccount_;
    }
    function feeFromTotalCost(uint total, uint fee) constant returns (uint) {
        return safeSub(safeMul(fee, total), safeDiv(safeMul(fee, total), 1 ether));
    }
    function safeDiv(uint a, uint b) internal returns (uint) {
        assert(b > 0);
        uint c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function takeBuyOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, address user) {

        if (amountGet == 0) throw;
        if (expires == 0) throw;
        if (amountGive == 0) throw;

        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, user);

        var buyAmount = safeMul(amountGet, safeDiv(msg.value, amountGive));
        var fee = safeSub(buyAmount, safeDiv(safeMul(buyAmount, makeFee), 1 ether));

        if (buyOrderBalances[hash] < fee) throw;

        var getFee = safeDiv(safeMul(takeFee, buyAmount), 1 ether);
        var giveFee = safeDiv(safeMul(makeFee, safeSub(buyAmount, fee)), 1 ether);

        if (etxAddress.balanceOf(user) < buyAmount - fee) throw;

        if (!etxAddress.transfer(user, buyAmount - fee)) throw;

        if (getFee >= buyAmount) {
            getFee = safeSub(getFee, buyAmount);
            if (!msg.sender.send(getFee)) throw;
        }

        if (safeAdd(giveFee, amountGive) <= amountGive) throw;

        if (!etxAddress.transfer(msg.sender, safeSub(giveFee, amountGive))) throw;

        emit Trade(tokenGet, buyAmount, tokenGive, amountGive, msg.sender, user);
    }
    function changeAdmin(address admin_) {
      if (msg.sender != admin) throw;
      admin = admin_;
    }
    function changeLastFreeBlock(uint _newBlock) {
      if (msg.sender != admin) throw;
      if (_newBlock > block.number + 100) throw;
      lastFreeBlock = _newBlock;
    }
    function calculateFeeForAccount(uint amount, uint fee, address sender) constant returns (uint) {
        if(etxAddress.balanceOf(sender) > 0) return 0;
        if(block.number <= lastFreeBlock) return 0;
        return calculateFee(amount, fee);
    }
    function changeETXAddress(address newETXAddress) {
      if (msg.sender != admin) throw;
      if (etxAddress.balanceAtBlock(block.number) > 0) throw;
      etxAddress = ETXInterface(newETXAddress);
    }
    function cancelAllSellOrders(address token, uint amount, uint expires) {
      bytes32 hash = sha256(this, token, amount, 0, expires, 0);
      if (sellOrderBalances[hash] == 0) throw;
      var amountToTransfer = sellOrderBalances[hash];
      delete sellOrderBalances[hash];
      if (!token.call(bytes4(sha3("transfer(address,uint256)")), msg.sender, amountToTransfer)) throw;
      emit Cancel(token, amount, 0, 0, expires, 0, msg.sender);
    }
    function feeFromTotalCostForAccount(uint amount, uint totalCost, address sender) constant returns (uint feeAmount) {
        if(etxAddress.balanceOf(sender) == 0) return 0;
        if(block.number <= lastFreeBlock) return 0;
        return calculateFee(amount, totalCost);
    }
    function changeTakeFee(uint newTakeFee) {
      if (msg.sender != admin) throw;
      if (newTakeFee < takeFee) throw;
      takeFee = newTakeFee;
    }
}

