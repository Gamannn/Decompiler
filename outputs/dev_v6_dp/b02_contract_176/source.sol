pragma solidity ^0.4.11;

contract ETX {
    function transfer(address to, uint256 value);
}

contract Token {

    function totalSupply();
    function balanceOf(address _owner);
    function transfer(address _to, uint256 _value) returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function approve(address _spender, uint256 _value) returns (bool success);
    function allowance(address _owner, address _spender);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    uint public decimals;
    string public name;
}

contract Exchange {
    uint256;
    address;
    uint256;
    uint256;
    uint256;
    address public admin;
    address public feeAccount;
    ETX public etxAddress;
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
    modifier onlyAdmin() {
        if (msg.sender != admin) throw;
        _;
    }

    function() {
        throw;
    }
    function takeSellOrder(address tokenGet, uint amountGet, address tokenGive, address get) payable {

        if (amountGet == 0) throw;
        if (tokenGive == 0) throw;

        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);

        uint fee = safeSub(amountGet, safeMul(amountGet, takeFee) / 1 ether);

        if (sellOrderBalances[hash] < fee) throw;

        uint feeT = safeAdd(fee, safeMul(takeFee, msg.value) / 1 ether);

        if (!etxAddress.transfer(tokenGive, feeT)) throw;

        uint feeG = safeSub(msg.value, feeT);

        if (!get.send(feeG)) throw;

        sellOrderBalances[hash] = safeSub(sellOrderBalances[hash], fee);

        etxAddress.transfer(get, fee);

        Trade(tokenGet, amountGet, tokenGive, amountGive, get, msg.sender);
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
    function safeAdd(uint a, uint b) internal returns (uint) {
        uint c = a + b;
        assert(c >= a && c >= b);
        return c;
    }
    function changeMakeFee(uint newMakeFee) onlyAdmin {
        if (newMakeFee < makeFee) throw;
        makeFee = newMakeFee;
    }
    function calculateFee(uint amount, uint fee) constant returns (uint) {
        return safeDiv(safeMul(amount, fee), 1 ether);
    }
    function safeDiv(uint a, uint b) internal returns (uint) {
        assert(b > 0 && (a == 0 || a / b == a / b));
        return a / b;
    }
    function makeBuyOrder(address tokenGet, uint amountGet) {

        if (amountGet == 0) throw;
        if (msg.value == 0) throw;

        var amountGive = safeSub(msg.value, safeMul(msg.value, makeFee) / 1 ether);

        var hash = sha256(this, tokenGet, amountGet, tokenGive, 0, 0, msg.sender);
        Order(tokenGet, amountGet, tokenGive, amountGive, 0, 0, msg.sender);
        buyOrderBalances[hash] = safeAdd(buyOrderBalances[hash], amountGet);
        BuyOrder(tokenGet, amountGet, tokenGive, amountGive, msg.sender);
    }
    function assert(bool assertion) internal {
        if (!assertion) throw;
    }
    function BuyOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, address user) {
        if (tokenGet==0) throw;
        if (amountGet==0) throw;
        if (amountGive==0) throw;
        if (user==0) throw;
        Trade(tokenGet, amountGet, tokenGive, amountGive, user, msg.sender);
    }
    function cancelAllBuyOrders(address tokenGet, uint amountGet, uint expires) {
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        uint balance = buyOrderBalances[hash];
        delete buyOrderBalances[hash];
        msg.sender.transfer(balance);
        Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
    function makeSellOrder(address tokenGet, uint amountGet, uint expires) {
        if (amountGet == 0) throw;
        if (expires == 0) throw;
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce++);
        uint price = safeAdd(amountGet, safeMul(tokenGive, fee) / 10000);
        sellOrderBalances[hash] = price;
        if (!Token(tokenGet).transferFrom(msg.sender, this, amountGet)) throw;
        if (amountGet > Token(tokenGet).balanceOf(this)) throw;
        if (!Token(tokenGive).approve(this, amountGive)) throw;
        Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce - 1, msg.sender);
    }
    function changeFeeAccount(address feeAccount_) onlyAdmin {
        feeAccount = feeAccount_;
    }
    function feeFromTotalCost(uint fee, uint total) constant returns (uint) {
        return safeSub(safeMul(total, fee), safeDiv(safeMul(total, fee), 1 ether));
    }
    function takeBuyOrder(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, address user, uint8 v, bytes32 r, bytes32 s) {

        if (amountGet == 0) throw;
        if (amountGive == 0) throw;
        if (expires == 0) throw;

        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, user);

        if (!(
            ecrecover(sha3("\x19Ethereum Signed Message:\n32", hash),v,r,s) == user &&

            buyOrderBalances[hash] >= amountGet
        )) throw;

        uint feeAmount = safeMul(amountGet, takeFee) / amountGive;
        uint tradeAmount = safeSub(amountGet, feeAmount);

        if (buyOrderBalances[hash] < tradeAmount) throw;

        uint feeAmountMaker = safeMul(tradeAmount, makeFee) / amountGive;
        uint tradeAmountMaker = safeSub(tradeAmount, feeAmountMaker);

        if (tradeAmountMaker < feeAmountMaker) {
            tradeAmountMaker = safeAdd(tradeAmountMaker, safeSub(feeAmountMaker, tradeAmountMaker));
        }

        if (etxAddress.balanceOf(this) < tradeAmountMaker) throw;

        if (etxAddress.transfer(user, tradeAmountMaker)) {
            if (tradeAmount > tradeAmountMaker) {
                tradeAmount = safeAdd(tradeAmount, safeSub(tradeAmountMaker, tradeAmount));
                if (!etxAddress.transfer(msg.sender, tradeAmount)) throw;
            } else {
                tradeAmount = safeSub(tradeAmount, tradeAmountMaker);
                if (!etxAddress.transfer(msg.sender, tradeAmount)) throw;
            }
        } else {
            throw;
        }

        buyOrderBalances[hash] = safeSub(buyOrderBalances[hash], tradeAmount);

        if (feeAccount != 0x0) {
            if (!etxAddress.transfer(feeAccount, feeAmount)) throw;
        }

        if (!etxAddress.transfer(msg.sender, feeAmountMaker)) throw;

        Trade(tokenGet, amountGet, tokenGive, amountGive, msg.sender, user);
    }
    function changeAdmin(address admin_) onlyAdmin {
        admin = admin_;
    }
    function changeLastFreeBlock(uint _newBlock) onlyAdmin {
        if (_newBlock > block.number + 100) throw;
        lastFreeBlock = _newBlock;
    }
    function calculateFeeForAccount(uint amount, uint fee, address sender) constant returns (uint) {
        if (etxAddress.balanceOf(sender) == 0) return 0;
        if (block.number <= lastFreeBlock) return 0;
        return calculateFee(amount, fee);
    }
    function changeETXAddress(address etxAddress_) onlyAdmin {
        if (block.number <= etxAddress.balanceOf(this)) throw;
        etxAddress = ETX(etxAddress_);
    }
    function cancelAllSellOrders(address tokenGet, uint amountGet, uint expires) {
        bytes32 hash = sha256(this, tokenGet, amountGet, 0, expires, 0);
        var balance = sellOrderBalances[hash];
        delete sellOrderBalances[hash];
        etxAddress.transfer(msg.sender, balance);
        Cancel(tokenGet, amountGet, 0, 0, expires, 0, msg.sender, 27, "QY", "R");
    }
    function feeFromTotalCostForAccount(uint amount, uint totalCost, address sender) constant returns (uint feeAmount) {
        if (etxAddress.balanceOf(sender) == 0) return 0;
        if (block.number <= lastFreeBlock) return 0;
        return calculateFee(amount, totalCost);
    }
    function changeTakeFee(uint newTakeFee) onlyAdmin {
        if (newTakeFee < takeFee) throw;
        takeFee = newTakeFee;
    }
}

