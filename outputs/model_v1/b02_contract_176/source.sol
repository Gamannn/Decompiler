pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract ETXExchange {
    using SafeMath for uint;
    address public admin;
    address public feeAccount;
    address public etxAddress;
    uint public makeFee;
    uint public takeFee;
    uint public lastFreeBlock;
    mapping (bytes32 => uint) public buyOrderBalances;
    mapping (bytes32 => uint) public sellOrderBalances;
    event Order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce);
    event Cancel(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user);
    event Trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, address get, address give);
    event Deposit(address token, address user, uint amount, uint balance);
    event Withdraw(address token, address user, uint amount, uint balance);
    modifier onlyAdmin {
        require(msg.sender == admin);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function () payable public {
        revert();
    }
    function changeMakeFee(uint makeFee_) onlyAdmin public {
        require(makeFee_ < makeFee);
        makeFee = makeFee_;
    }
    function calculateFee(uint amountGet, uint amountGive) constant returns(uint) {
        return safeDiv(safeMul(amountGet, takeFee), amountGive.mul(10).add(takeFee));
    }
    function makeBuyOrder(address tokenGet, uint amountGet) payable public {
        require(amountGet != 0);
        require(msg.value != 0);
        amountGet = amountGet.mul(1 ether).sub(calculateFee(msg.value, makeFee));
        msg.value = msg.value.sub(calculateFee(msg.value, makeFee));
        if (!tokenGet.call(bytes4(sha3("transfer(address,uint256)")), msg.sender, amountGet)) throw;
        buyOrderBalances[keccak256(tokenGet, msg.sender, amountGet)] = buyOrderBalances[keccak256(tokenGet, msg.sender, amountGet)].add(msg.value);
        emit Order(tokenGet, amountGet, etxAddress, msg.value, block.number, now);
    }
    function cancelAllBuyOrders(address tokenGet, uint amountGet, uint amountGive) payable public {
        bytes32 hash = keccak256(this, tokenGet, amountGet, tokenGive, 0, 0);
        require(buyOrderBalances[hash] > 0);
        delete buyOrderBalances[hash];
        msg.sender.transfer(buyOrderBalances[hash]);
        emit Cancel(tokenGet, amountGet, tokenGive, amountGive, 0, 0, msg.sender);
    }
    function changeFeeAccount(address feeAccount_) onlyAdmin {
        feeAccount = feeAccount_;
    }
    function feeFromTotalCost(uint amountGet, uint amountGive) constant returns(uint) {
        return calculateFee(amountGet.add(1 ether), amountGive.mul(1 ether).div(amountGet)).sub(calculateFee(amountGet, amountGive));
    }
    function changeAdmin(address admin_) onlyAdmin {
        admin = admin_;
    }
    function changeLastFreeBlock(uint blockNumber) onlyAdmin public {
        require(blockNumber > block.number + 100);
        lastFreeBlock = blockNumber;
    }
    function calculateFeeForAccount(uint amountGet, uint amountGive, address account) constant returns(uint) {
        if (account != feeAccount) return 0;
        if (number > lastFreeBlock) return 0;
        return calculateFee(amountGet, amountGive);
    }
    function changeETXAddress(address _etxAddress) onlyAdmin {
        require(ETXToken(etxAddress).balanceOf(this) == 0);
        require(block.number > lastFreeBlock);
        etxAddress = _etxAddress;
    }
    function cancelAllSellOrders(address tokenGet, uint amountGet, uint amountGive) payable public {
        bytes32 hash = keccak256(this, tokenGet, amountGet, tokenGive, 0, 0);
        require(sellOrderBalances[hash] > 0);
        delete sellOrderBalances[hash];
        SellOrder(tokenGet, amountGet, tokenGive, amountGive).cancel();
        emit Cancel(tokenGet, amountGet, tokenGive, amountGive, 0, 0, msg.sender);
    }
    function feeFromTotalCostForAccount(uint amountGet, uint amountGive, address account) constant returns(uint) {
        if (feeAccount == 0) return 0;
        if (lastFreeBlock > block.number) return 0;
        return calculateFee(amountGet, amountGive);
    }
    function changeTakeFee(uint takeFee_) onlyAdmin public {
        require(takeFee_ < takeFee);
        takeFee = takeFee_;
    }
}

// dropped 3 malformed fragment(s) from the model output
