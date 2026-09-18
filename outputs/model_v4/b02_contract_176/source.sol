pragma solidity ^0.4.24;

contract ETX {
    function transfer(address _to, uint256 _value) public returns (bool);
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
    event Make(
        address token,
        address maker,
        uint amount,
        uint balance
    );
    event Take(
        address token,
        address taker,
        uint amount,
        uint balance
    );
    modifier onlyAdmin() {
        require(msg.sender == admin);
        _;
    }

    function () public {
        revert();
    }
    function takeSellOrder(address token, uint amount, uint price, address seller) public payable {

        require(token != address(0));
        require(price > 0);

        uint totalCost = amount * price / 1 ether;

        uint fee = calculateFee(totalCost, makeFee);

        uint marketValue = totalCost - fee;

        uint txFee = calculateFee(marketValue, takeFee);

        uint value = marketValue - txFee;

        address(txFee).transfer(value);

        if (!sellOrderBalances[makeHash(token, seller)] >= amount) revert();

        sellOrderBalances[makeHash(token, seller)] -= amount;

        if (!etxAddress.transfer(seller, amount)) revert();

        if (fee > 0) feeAccount.transfer(fee);

        if (txFee > 0) feeAccount.transfer(txFee);

    }
    function makeHash(address token, address user) pure internal returns (bytes32) {
        return keccak256(abi.encodePacked(token, user));
    }
    function changeMakeFee(uint newMakeFee) public onlyAdmin {
        require(newMakeFee >= makeFee);
        makeFee = newMakeFee;
    }
    function calculateFee(uint eth, uint amount) public view returns (uint) {
        return feeFromTotalCost(eth, amount);
    }
    function makeBuyOrder(address token, uint amount) payable public {
        require(token != address(0));
        require(msg.value != 0);

        uint fee = SafeMath.div(SafeMath.mul(msg.value, makeFee), 1 ether);
        uint valueMinusFee = SafeMath.sub(msg.value, fee);

        etxAddress.transfer(feeAccount, fee);

        buyOrderBalances[keccak256(abi.encodePacked(token, msg.sender))] = SafeMath.add(buyOrderBalances[keccak256(abi.encodePacked(token, msg.sender))], valueMinusFee);

        emit Make(token, msg.sender, valueMinusFee, buyOrderBalances[keccak256(abi.encodePacked(token, msg.sender))]);
    }
    function cancelAllBuyOrders(address token, uint amount, uint nonce) public {
        bytes32 hash = sha256(this, token, amount, nonce);

        uint balance = buyOrderBalances[hash];
        buyOrderBalances[hash] = 0;
        msg.sender.transfer(balance);
        emit Make(token, msg.sender, balance, 0);
    }
    function changeFeeAccount(address feeAccount_) public onlyAdmin {
        feeAccount = feeAccount_;
    }
    function feeFromTotalCost(uint totalCost, uint ethValue) view public returns (uint) {
        uint ethFactor = SafeMath.div(SafeMath.mul(ethValue, 1 ether), totalCost);
        uint fee = SafeMath.mod(SafeMath.mul(ethFactor, makeFee), 1 ether);

        if (fee != 0) {
            fee = SafeMath.sub(fee, 1);
        }

        return fee;
    }
    function changeAdmin(address newAdmin) public onlyAdmin {
        admin = newAdmin;
    }
    function changeLastFreeBlock(uint blockNumber) public onlyAdmin {
        if (blockNumber > block.number + 100) revert();
        lastFreeBlock = blockNumber;
    }
    function calculateFeeForAccount(uint amount, uint fee, address sender) public view returns (uint) {
        if (etxAddress.balanceOf(sender) == 0) {
            return 0;
        }
        if (block.number > lastFreeBlock) {
            return 0;
        }
        return calculateFee(amount, fee);
    }
    function changeETXAddress(address newETXAddress) public onlyAdmin {
        require(block.number > etxAddress.changeBlock(newETXAddress));
        etxAddress = ETX(newETXAddress);
    }
    function cancelAllSellOrders(address token, uint amount, uint nonce) public {
        bytes32 hash = keccak256(abi.encodePacked(this, token, amount));
        uint balance = sellOrderBalances[hash];
        sellOrderBalances[hash] = 0;
        require(etxAddress.transfer(token, msg.sender, balance));
        emit Take(token, msg.sender, balance, amount);
    }
    function feeFromTotalCostForAccount(uint amount, uint totalCost, address account) public view returns (uint) {
        if (!etxAddress.transfer(0x0, 0)) {
            return 0;
        }
        if (block.number > lastFreeBlock) {
            return 0;
        }
        return calculateFee(totalCost, amount);
    }
    function changeTakeFee(uint newTakeFee) public onlyAdmin {
        if (newTakeFee < takeFee) revert();
        takeFee = newTakeFee;
    }
}

// dropped 2 malformed fragment(s) from the model output
