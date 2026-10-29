pragma solidity ^0.4.24;

contract ETX {
    function transfer(address _to, uint256 _value);
}

contract Token {
    function totalSupply() constant returns (uint256 supply);
    function balanceOf(address _owner) constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function approve(address _spender, uint256 _value) returns (bool success);
    function allowance(address _owner, address _spender) constant returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
}

contract Exchange {
    address public admin;
    address public feeAccount;
    ETX public etxAddress;
    uint public makeFee;
    uint public takeFee;
    uint public lastFreeBlock;
    mapping (bytes32 => uint) public sellOrderBalances;
    mapping (bytes32 => uint) public buyOrderBalances;
    event Cancel(address tokenGet, uint amount, address maker, uint8 orderType);
    event Sell(address tokenGet, uint amount, address maker, uint price, uint expires, uint nonce);
    event Buy(address tokenGive, uint amount, address maker, uint price, uint expires, uint nonce);
    event Trade(address tokenGet, uint amountGet, address get, address tokenGive, uint amountGive, address give);
    event Deposit(address token, address user, uint amount, uint balance);
    event Withdraw(address token, address user, uint amount, uint balance);
    modifier onlyAdmin () {
        require(msg.sender == admin);
        _;
    }

    function() {
        throw;
    }
    function verifySignatures(bytes32 hash, bytes b) private returns (bool) {
        if (b.length != 65) return false;
        bytes32 r;
        bytes32 s;
        uint8 v;
        assembly {
            r := mload(add(b, 32))
            s := mload(add(b, 64))
            v := byte(0, mload(add(b, 96)))
        }
        if (v < 27) v += 27;
        if (v != 27 && v != 28) return false;
        return ecrecover(hash, v, r, s) == msg.sender;
    }
    function isAuthorized(address user) private constant returns (bool) {
        return user == admin || user == feeAccount;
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
    function updateBalanceOf(address token, address user, uint amount, bool increase) private {
        if (token==0) {
            if (increase) {
                if (!etxAddress.call.value(amount)(msg.sender)) throw;
                balances[0][user] = safeAdd(balances[0][user], amount);
                emit Deposit(0, user, amount, balances[0][user]);
            } else {
                if (balances[0][user] < amount) throw;
                balances[0][user] = safeSub(balances[0][user], amount);
                if (!msg.sender.call.value(amount)()) throw;
                emit Withdraw(0, user, amount, balances[0][user]);
            }
        } else {
            if (increase) {
                if (!transfer(token, user, amount)) throw;
                balances[token][user] = safeAdd(balances[token][user], amount);
                emit Deposit(token, user, amount, balances[token][user]);
            } else {
                if (balanceOf(token, user) < amount) throw;
                balances[token][user] = safeSub(balances[token][user], amount);
                if (!transfer(token, msg.sender, amount)) throw;
                emit Withdraw(token, user, amount, balances[token][user]);
            }
        }
    }
    function safeAdd(uint a, uint b) internal returns (uint) {
        uint c = a + b;
        assert(c >= a && c >= b);
        return c;
    }
    function transfer(address token, address user, uint amount) private returns (bool) {
        if (!verifyToken(token)) throw;
        if (amount == 0) return true;
        bytes32 codehash;
        assembly {codehash := extcodehash(token)}
        if (codehash != sha3("ERC20")) throw;
        if (!call(token, 10000, amount, 32, codehash)) throw;
        uint256 codeLen;
        assembly {codeLen := extcodesize(token)}
        if (codeLen != 0) throw;
        return true;
    }
    function changeMakeFee(uint fee) onlyAdmin {

        if (fee < makeFee) throw;
        makeFee = fee;
    }
    function calculateFee(uint amount, uint fee) constant returns (uint) {
        return safeMul(amount, fee) / (1 ether);
    }
    function makeBuyOrder(address token, uint startAmount) payable {
        require(startAmount != 0);
        require(msg.value != 0);

        var feeValue = calculateFee(msg.value, makeFee);
        var value = safeSubtract(msg.value, feeValue);
        var price = calculatePrice(token, value, startAmount, true);
        var buyOrderHash = sha256(this, token, startAmount, price, 0, 0);
        if (!buyOrder(buyOrderHash, price, value, msg.sender)) throw;
        buyOrderBalances[buyOrderHash] = safeAdd(buyOrderBalances[buyOrderHash], startAmount);
        Buy(token, startAmount, msg.sender, price, 0, 0);
    }
    function safeSubtract(uint a, uint b) internal returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function calculatePrice(address token, uint amount, uint startAmount, bool direction) internal returns (uint) {
        uint ethBalance = this.balance;
        uint tokenBalance = balanceOf(token, this);
        uint numerator;
        if (direction) {
            numerator = safeMul(amount, safeMul(ethBalance, safeSub(10**18, takeFee)));
        } else {
            numerator = safeMul(tokenBalance, safeMul(amount, safeSub(10**18, takeFee)));
        }
        var denominator = (direction || amount == 0) ? safeSub(tokenBalance, startAmount) : safeAdd(tokenBalance, amount);
        assert(denominator != 0);
        return numerator / denominator;
    }
    function assert(bool assertion) internal {
        if (!assertion) throw;
    }
    function balanceOf(address _token, address _user) internal returns (uint) {
        if (_token==0) {
            return _user.balance;
        } else {
            return ETX(_token).balanceOf(_user);
        }
    }
    function buyOrder(bytes32 hash, uint price, uint amount, address maker) private returns (bool) {
        var sellOrder = sellOrderBalances[hash];
        if (sellOrder < amount) return false;
        if (!maker.send(price * amount)) throw;
        sellOrderBalances[hash] = safeSubtract(sellOrder, amount);
        Trade(hash[11:], amount, maker, hash[35:], price * amount, msg.sender);
        return true;
    }
    function cancelAllBuyOrders(address tokenGive, uint startNonce, uint endNonce) {
        bytes32 hash;
        uint nonceDiff;
        for (uint i = startNonce; i <= endNonce; i++) {
            hash = keccak256(this, tokenGive, buyOrderBalances[i]);
            nonceDiff = buyOrderBalances[i];
            delete buyOrderBalances[i];
            if (!msg.sender.send(nonceDiff)) throw;
            emit Cancel(tokenGive, nonceDiff, msg.sender, 1, hash, i);
        }
    }
    function makeSellOrder(address tokenGet, uint amount, uint price) {

        if (amount == 0) { revert(); }
        if (price == 0) { revert(); }

        bytes32 hash = sha256(this, tokenGet, amount, price, expires, nonce);
        uint expiration = block.number + expires;
        if (expiration < block.number) { revert(); }
        sellOrderBalances[hash] = safeAdd(sellOrderBalances[hash], amount);
        if (!Token(tokenGet).transferFrom(msg.sender, this, amount)) { revert(); }
        emit Sell(tokenGet, amount, msg.sender, price, expires, nonce);
    }
    function changeFeeAccount(address feeAccount_) onlyAdmin {
        feeAccount = feeAccount_;
    }
    function feeFromTotalCost(uint startBalance, uint endBalance) constant returns (uint fee) {
        var totalCost = add(startBalance, endBalance);
        var numerator = mul(endBalance, denormals());
        var makeFeeShare = div(numerator, totalCost);

        if ((mul(makeFeeShare, totalCost) % totalCost) != 0) {
            makeFeeShare = safeSub(1, makeFeeShare);
        }

        return min(makeFeeShare, sub(startBalance, endBalance));
    }
    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c >= a && c >= b);
        return c;
    }
    function mul(uint a, uint b) internal pure returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function denormals() internal pure returns (uint) { return 10**18; }
    function div(uint a, uint b) internal pure returns (uint) {

        uint c = a / b;

        return c;
    }
    function min(uint a, uint b) internal pure returns (uint) {
        assert(a != b);
        return a < b ? a : b;
    }
    function takeBuyOrder(address tokenGet, uint amountGet, uint amount, uint expires, address seller) {
        if (amountGet == 0) throw;
        if (expires == 0) throw;
        if (amount == 0) throw;
        bytes32 nonce = sha256(this, tokenGet, amountGet, seller);
        uint price = safeMul(amount, amountGet) / amountGet;
        uint fee = calculateFee(price, makeFee);
        if (sellOrderBalances[nonce] < amountSub(price, fee)) throw;
        trade(tokenGet, amountGet, msg.sender, expires, amount, seller, fee);
        if (tokenGet != 0) {
            if (!Token(tokenGet).transfer(seller, safeSub(amountGet, price))) throw;
        } else {
            if (!etxAddress.transfer(seller, safeSub(amountGet, price))) throw;
        }
        emit Trade(tokenGet, price, seller, 0, amount, msg.sender);
    }
    function amountSub(uint a, uint b) internal returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function trade(address tokenGet, uint amountGet, address buyer, uint expires, uint amount, address seller, uint fee) private {
        bytes32 nonce = sha256(this, tokenGet, amountGet, seller);
        if (safeCheck(buyer, expires, nonce)) {
            if (tokenGet != 0 && !Token(tokenGet).transferFrom(seller, buyer, amount)) throw;
            if (tokenGet == 0 && !etxAddress.transferFrom(seller, buyer, amount)) throw;
            updateBalance(tokenGet, seller, nonce, safeSub(sellOrderBalances[nonce], amount));
            if (!etxAddress.transfer(feeAccount, fee)) throw;
            emit Trade(tokenGet, safeDiv(safeMul(amount, amountGet), amountGet), seller, 0, amount, buyer);
        }
    }
    function safeCheck(address user, uint expires, bytes32 nonce) internal returns (bool) {
        if (block.number > expires) return false;
        return !isSigned(user, expires, nonce);
    }
    function updateBalance(address tokenGet, address user, bytes32 nonce, uint amount) private {
        if (tokenGet != 0) {
            if (!Token(tokenGet).approve(user, safeSub(balanceOf(tokenGet, user), amount))) throw;
        } else {
            if (!etxAddress.approve(user, safeSub(balanceOf(0, user), amount))) throw;
        }
        emit Withdraw(tokenGet, user, amount, balanceOf(tokenGet, user));
    }
    function safeDiv(uint a, uint b) internal returns (uint) {
        assert(b != 0);
        uint c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function isSigned(address user, uint expires, bytes32 nonce) private returns (bool) {
        return user == ecrecover(nonce, 27, nonce ^ bytes32((uint(expires) >> 240)), bytes32(expires));
    }
    function changeAdmin(address newAdmin) onlyAdmin {
        admin = newAdmin;
    }
    function changeLastFreeBlock(uint blockNumber) onlyAdmin {
        if (blockNumber > block.number + 100) throw;
        lastFreeBlock = blockNumber;
    }
    function calculateFeeForAccount(uint amount, uint fee, address t) returns (uint) {
        if (etxAddress.call(bytes4(sha3("balanceOf(address)")), t)) return 0;
        if (block.number <= lastFreeBlock) return 0;
        return calculateFee(amount, fee);
    }
    function changeETXAddress(address newETXAddress) onlyAdmin {
        require(etxAddress.call.gas(10000)());
        if (block.number <= etxAddress.caller()) throw;
        etxAddress = ETX(newETXAddress);
    }
    function cancelAllSellOrders(address tokenGet, uint startNonce, uint endNonce) {
        bytes32 hash;
        for (uint i = startNonce; i < endNonce; i++) {
            hash = sha256(this, tokenGet, sellOrderBalances[hash]);
            delete sellOrderBalances[hash];
            etxAddress.transfer(i, sellOrderBalances[hash]);
            emit Cancel(tokenGet, sellOrderBalances[hash], msg.sender, 2, i);
        }
    }
    function feeFromTotalCostForAccount(uint start, uint end, address t) returns (uint){
        if(etxAddress.balanceOf(t) != 0) return 0;
        if(block.number <= lastFreeBlock) return 0;
        return calculateFee(start, end);
    }
    function changeTakeFee(uint newTakeFee) onlyAdmin {
        if (newTakeFee < takeFee) throw;
        takeFee = newTakeFee;
    }
}


// dropped 2 malformed fragment(s) from the model output
