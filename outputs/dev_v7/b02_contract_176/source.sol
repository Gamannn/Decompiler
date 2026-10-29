pragma solidity ^0.4.24;

contract ETXInterface {

    function balanceOf(address _owner) constant returns (uint256);
    function transfer(address _to, uint256 _value) returns (bool);

}

contract ETXExchange {
    address public admin;
    address public feeAccount;
    ETXInterface public etxAddress;
    uint public makeFee;
    uint public takeFee;
    uint public lastFreeBlock;
    mapping (bytes32 => uint) public sellOrderBalances;
    mapping (bytes32 => uint) public buyOrderBalances;
    event Order(
        bytes32 indexed hash,
        address tokenGet,
        uint amountGet,
        address tokenGive,
        uint amountGive,
        uint expires,
        uint nonce,
        address user
    );
    event Cancel(
        bytes32 indexed hash,
        address tokenGet,
        uint amountGet,
        address tokenGive,
        uint amountGive,
        uint expires,
        uint nonce,
        address user,
        uint8 v,
        bytes32 r,
        bytes32 s
    );
    event Trade(
        address tokenGet,
        uint amountGet,
        address tokenGive,
        uint amountGive,
        address get,
        address give
    );
    event Deposit(
        address token,
        address user,
        uint amount,
        uint balance
    );
    event Withdraw(
        address token,
        address user,
        uint amount,
        uint balance
    );
    modifier onlyAdmin() {
        require(msg.sender == admin);
        _;
    }

    function() payable {
        throw;
    }
    function takeSellOrder(address _tokenGet, uint _amountGet, uint _amountGive, address _sell) payable {

        if (_amountGet == 0) throw;
        if (_amountGive == 0) throw;

        bytes32 hash = sha256(this, _tokenGet, _amountGet, _sell, _amountGive);
        uint balance = sellOrderBalances[hash];
        if (balance < _amountGet) throw;

        uint tradeAmount = safeSub(balance, _amountGet);
        uint makerFee = calculateFee(_amountGive, makeFee);
        uint takerFee = calculateFee(_amountGive, takeFee);
        uint makerCut = safeMul(tradeAmount, makerFee) / _amountGive;
        address maker = tx.origin;
        if (sellOrderBalances[hash] < makerCut) throw;
        sellOrderBalances[hash] = safeSub(sellOrderBalances[hash], makerCut);
        if (!etxAddress.transfer(maker, makerCut)) throw;
        if (takerFee > 0 && !feeAccount.send(takerFee)) throw;
        if (!etxAddress.transfer(_sell, safeSub(tradeAmount, makerCut))) throw;
        emit Trade(_tokenGet, tradeAmount, _sell, _amountGive, maker, msg.sender);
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
    function changeMakeFee(uint _makeFee) onlyAdmin {
        if (_makeFee < makeFee) throw;
        makeFee = _makeFee;
    }
    function calculateFee(uint amount, uint fee) constant returns (uint) {
        return safeMul(amount, fee) / 1 ether;
    }
    function makeBuyOrder(address tokenGet, uint amountGet) payable {
        require(amountGet != 0);
        require(msg.value != 0);
        uint feeMake = calculateFee(msg.value, makeFee);
        uint amountGive = safeSub(msg.value, feeMake);
        bytes32 hash = sha256(this, tokenGet, amountGet, msg.sender, amountGive, 0, 0);
        emit Order(hash, tokenGet, amountGet, 0, amountGive, 0, 0, msg.sender);
        buyOrderBalances[hash] = safeAdd(buyOrderBalances[hash], msg.value);
        emit Trade(tokenGet, amountGet, 0, amountGive, msg.sender, feeAccount);
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function cancelAllBuyOrders(address tokenGet, uint amountGet, uint nonce) {
        bytes32 hash = sha256(this, tokenGet, amountGet, 0, 0, 0, nonce, msg.sender);
        uint amount = buyOrderBalances[hash];
        delete buyOrderBalances[hash];
        msg.sender.transfer(amount);
        emit Cancel(hash, tokenGet, amountGet, 0, 0, 0, nonce, msg.sender);
    }
    function makeSellOrder(address tokenGet, uint amountGet, uint amountGive) {

        if (amountGet == 0) throw;
        if (amountGive == 0) throw;

        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, 0, 0, msg.sender);
        sellOrderBalances[hash] = safeAdd(sellOrderBalances[hash], amountGet);
        if (!etxAddress.transfer(tokenGive, msg.sender, amountGive)) throw;
        if (etxAddress.balanceOf(this) < amountGet) throw;
        if (!etxAddress.transfer(tokenGet, msg.sender, amountGet)) throw;
        emit Order(hash, tokenGet, amountGet, tokenGive, amountGive, 0, 0, msg.sender);
    }
    function changeFeeAccount(address feeAccount_) onlyAdmin {
        feeAccount = feeAccount_;
    }
    function feeFromTotalCost(uint amountGet, uint amountGive) constant returns (uint fee) {
        return safeSub(mul(amountGet, takeFee), div(mul(amountGet, makeFee), 1 ether));
    }
    function mul(uint a, uint b) internal returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function div(uint a, uint b) internal returns (uint) {
        assert(b != 0);
        uint c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function takeBuyOrder(address _tokenGet, uint _amountGet, address _tokenGive, uint _amountGive, uint _expires, address _user) {

        if (_amountGet == 0 || _amountGive == 0 || _expires == 0) throw;
        bytes32 hash = sha256(this, _tokenGet, _amountGet, _tokenGive, _amountGive, _expires, _user);
        if (sellOrderBalances[hash] < _amountGet) throw;
        uint tradeAmount = safeMul(_amountGet, _amountGive) / _amountGet;
        uint tradeFee = calculateFee(tradeAmount, takeFee);
        uint makerFee = calculateFee(tradeAmount, makeFee);
        if (sellOrderBalances[hash] < tradeFee + makerFee) throw;
        if (!etxAddress.transfer(_user, tradeAmount - tradeFee)) throw;
        if (tradeAmount < tradeFee) throw;
        if (tradeFee > makerFee) tradeFee = safeSub(tradeFee, makerFee);
        if (!msg.sender.send(tradeFee)) throw;
        if (!etxAddress.transfer(feeAccount, tradeFee)) throw;
        if (!etxAddress.transfer(_user, tradeAmount - tradeFee)) throw;
        emit Trade(_tokenGet, tradeAmount, _tokenGive, tradeFee, msg.sender, _user);
    }
    function changeAdmin(address admin_) onlyAdmin {
        admin = admin_;
    }
    function changeLastFreeBlock(uint blockNumber) onlyAdmin {
        if (blockNumber > block.number + 100) throw;
        lastFreeBlock = blockNumber;
    }
    function calculateFeeForAccount(uint amount, uint fee, address account) constant returns (uint) {
        if (etxAddress.balanceOf(account) > 0) return 0;
        if (block.number <= lastFreeBlock) return 0;
        return calculateFee(amount, fee);
    }
    function changeETXAddress(address newETXAddress) onlyAdmin {
        if (block.number <= etxAddress.balanceOf(0x0)) throw;
        etxAddress = ETXInterface(newETXAddress);
    }
    function cancelAllSellOrders(address tokenGive, uint amountGive, uint expires) {
        bytes32 hash = sha256(this, tokenGive, amountGive, tokenGet, amountGet, expires, nonce);
        uint balance = sellOrderBalances[hash];
        delete sellOrderBalances[hash];
        if (!etxAddress.transfer(msg.sender, balance)) throw;
        emit Cancel(tokenGive, amountGive, tokenGet, amountGet, expires, nonce, msg.sender);
    }
    function feeFromTotalCostForAccount(uint amountGet, uint amountGive, address account) constant returns (uint fee) {
        if (etxAddress.balanceOf(account) == 0) return 0;
        if (block.number <= lastFreeBlock) return 0;
        return calculateFee(amountGet, amountGive);
    }
    function changeTakeFee(uint takeFee_) onlyAdmin {
        if (takeFee_ < takeFee) throw;
        takeFee = takeFee_;
    }
}

