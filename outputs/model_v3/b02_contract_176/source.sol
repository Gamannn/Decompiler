pragma solidity ^0.4.24;

contract ETX {
    function transfer(address to, uint256 value) public returns (bool);
}

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
    if (a == 0) {
      return 0;
    }
    c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    return a / b;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
    c = a + b;
    assert(c >= a);
    return c;
  }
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
    event Order(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user);
    event Cancel(address tokenGet, uint amountGet, address tokenGive, uint amountGive, uint expires, uint nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event Trade(address tokenGet, uint amountGet, address tokenGive, uint amountGive, address get, address give);
    event Deposit(address token, address user, uint amount, uint balance);
    event Withdraw(address token, address user, uint amount, uint balance);
    modifier onlyAdmin() {
        require(msg.sender == admin);
        _;
    }

    function() public {
        revert();
    }
    function sellOrderBalances(bytes32 hash) public constant returns (uint) {
        return sellOrderBalances[hash];
    }
    function changeMakeFee(uint makeFee_) public onlyAdmin {
        if (makeFee_ < makeFee) revert();
        makeFee = makeFee_;
    }
    function calculateFee(uint amount, uint fee) public pure returns (uint) {
        return safeDiv(safeMul(amount, fee), 1 ether);
    }
    function safeMul(uint a, uint b) internal pure returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function safeDiv(uint a, uint b) internal pure returns (uint) {
        assert(b > 0);
        uint c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function makeBuyOrder(address tokenGet, uint amountGet) payable public {

        require(tokenGet != address(0));
        require(msg.value != 0);

        uint marketAmount = safeDiv(safeMul(msg.value, 1 ether), amountGet);
        uint feeAmount = safeSub(marketAmount, safeMul(makeFee, marketAmount / 1 ether));

        assert(feeAmount >= 0 && feeAmount <= marketAmount);

        if (!etxAddress.transfer(this, msg.value)) revert();
        buyOrderBalances[sha3(tokenGet, amountGet)] = safeAdd(buyOrderBalances[sha3(tokenGet, amountGet)], feeAmount);
        emit Order(tokenGet, amountGet, address(etxAddress), marketAmount, 0, 0, msg.sender);
    }
    function safeDiv_(uint a, uint b, bool roundUp) internal pure returns (uint) {
        uint c = a / b;
        if (roundUp) {
            if (a % b > 0) c += 1;
        }
        return c;
    }
    function safeSub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function buyOrderBalances(bytes32 hash) public constant returns (uint) {
        return buyOrderBalances[hash];
    }
    function cancelAllBuyOrders(address tokenGet, uint amountGet, uint expires) public {
        bytes32 hash = sha256(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce);
        if (buyOrderBalances[hash] > 0) {
            uint amount = buyOrderBalances[hash];
            delete buyOrderBalances[hash];
            msg.sender.transfer(amount);
            emit Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
        }
    }
    function changeFeeAccount(address feeAccount_) public onlyAdmin {
        feeAccount = feeAccount_;
    }
    function feeFromTotalCost(uint amountGet, uint amountGive) constant public returns (uint) {
        return safeAdd(safeDiv(amountGet, amountGive), safeMod(safeDiv(safeMul(amountGet, makeFee), 1 ether), safeDiv(amountGive, 1 ether)));
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function safeMod(uint a, uint b) internal pure returns (uint) {
        assert(b != 0);
        return a % b;
    }
    function changeAdmin(address admin_) public onlyAdmin {
        admin = admin_;
    }
    function changeLastFreeBlock(uint lastFreeBlock_) public onlyAdmin {
        require(lastFreeBlock_ <= block.number + 100);
        lastFreeBlock = lastFreeBlock_;
    }
    function calculateFeeForAccount(uint amountGet, uint amountGive, address user) public view returns (uint) {
        if (etxAddress == address(0)) return 0;
        if (block.number > lastFreeBlock) return 0;
        return calculateFee(amountGet, amountGive);
    }
    function changeETXAddress(address etxAddress_) public onlyAdmin {
        require(block.number > etxAddress_.delegatecall(bytes4(sha3("deposit(address,uint256)")), address(0), 0).returndatasize);
        etxAddress = ETX(etxAddress_);
    }
    function cancelAllSellOrders(address tokenGet, uint amountGet, uint expires) public {

        bytes32 hash = sha256(this, tokenGet, amountGet, 0, expires);

        if (sellOrderBalances[hash] > 0) {
            uint amount = sellOrderBalances[hash];
            delete sellOrderBalances[hash];

            assert(etxAddress.transfer(msg.sender, amount));

            emit Cancel(tokenGet, amountGet, 0, 0, expires, 0, msg.sender, 27, keccak256(r), keccak256(s));
        }
    }
    function feeFromTotalCostForAccount(uint amountGet, uint amountGive, address sender) public view returns(uint) {
        if (etxAddress == address(0)) return 0;
        if (block.number > lastFreeBlock) return 0;
        return calculateFee(amountGet, amountGive);
    }
    function changeTakeFee(uint takeFee_) public onlyAdmin {
        if (takeFee_ < takeFee) revert();
        takeFee = takeFee_;
    }
}

// dropped 4 malformed fragment(s) from the model output
