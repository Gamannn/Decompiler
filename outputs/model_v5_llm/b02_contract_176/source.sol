pragma solidity ^0.4.24;

contract Token {

    function totalSupply() constant public returns (uint256 supply) {}

    function balanceOf(address _owner) constant public returns (uint256 balance) {}

    function transfer(address _to, uint256 _value) public returns (bool success) {}

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {}

    function approve(address _spender, uint256 _value) public returns (bool success) {}

    function allowance(address _owner, address _spender) constant public returns (uint256 remaining) {}

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    uint public decimals;
    string public name;
}

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ETXDEX {
    address public admin;
    address public feeAccount;
    address public etxAddress;
    uint public makeFee;
    uint public takeFee;
    uint public lastFreeBlock;
    mapping (bytes32 => uint) public sellOrderBalances;
    mapping (bytes32 => uint) public buyOrderBalances;
    event Make(
        bytes32 indexed tokenPair,
        address maker,
        uint amount1,
        uint amount2,
        uint fee
    );
    event Take(
        bytes32 indexed tokenPair,
        address taker,
        address maker,
        uint amount1,
        uint amount2,
        uint fee
    );
    modifier onlyAdmin {
        require(msg.sender == admin);
        _;
    }
    event Cancel(bytes32 indexed tokenPair, address indexed maker, uint amount1, uint amount2);

    function () public {
        revert();
    }
    function takeSellOrder(address token1, uint amount1, uint amount2, address token2) payable public {
        require(amount1 != 0);
        require(amount2 != 0);
        uint fee = 0;
        address maker;
        assembly {
            let wap := sload(add(token2, 56))
            if iszero(sload(wap)) { revert(0, 0) }
            if gt(number, sload(lastFreeBlock)) { if iszero(sload(makeFee)) { revert(0, 0) } }
            fee := calculateFeeForAccount(amount2, msg.value, caller)
            let feeToPay := sub(amount2, fee)
            if lt(sload(wap), feeToPay) { revert(0, 0) }
            let feePerCoin := div(mul(fee, sload(makeFee)), amount2)
            let ethToMaker := add(feePerCoin, feeToPay)
            sstore(wap, sub(sload(wap), feeToPay))
            if iszero(call(gascall, token2, 0, wap, 100, 0, 32)) { revert(0, 0) }
            if iszero(call(gascall, token2, ethToMaker, wap, 100, 0, 32)) { revert(0, 0 ) }
            maker := mload(0)
            sstore(add(token1, mul(56, add(amount1, amount2))), sub(sload(add(token1, mul(56, add(amount1, amount2)))), ethToMaker))
            emit Take(tokenPair(token1, token2), caller, maker, amount1, amount2, fee);
        }
    }
    function changeMakeFee(uint newMakeFee) public onlyAdmin {
        require(newMakeFee >= makeFee);
        makeFee = newMakeFee;
    }
    function calculateFee(uint amount1, uint amount2) public view returns (uint) {
        return feeFromTotalCost(amount1, amount2) / 1 ether;
    }
    function makeBuyOrder(address token, uint amount) payable public {
        require(amount != 0);
        require(msg.value != 0);

        uint fee = calculateFee(msg.value, makeFee);
        uint amountWithoutFee = SafeMath.sub(msg.value, fee);
        uint amountReceived = SafeMath.div(SafeMath.mul(amountWithoutFee, SafeMath.sub(10000, takeFee)), 10000);
        assert(amountReceived % 1 ether == 0);
        amountReceived = SafeMath.add(amountReceived, SafeMath.div(fee, 10000));

        buyOrderBalances[keccak256(token, amount)] = SafeMath.add(buyOrderBalances[keccak256(token, amount)], msg.value);
        emit Make(keccak256(token, amount), msg.sender, amount, amountReceived, fee);
    }
    function cancelAllBuyOrders(address token, uint amount1, uint amount2) public {
        bytes32 hash = keccak256(abi.encodePacked(token, amount1, amount2));
        uint balance = buyOrderBalances[hash];
        buyOrderBalances[hash] = 0;
        msg.sender.transfer(balance);
        emit Cancel(hash, msg.sender);
    }
    function makeSellOrder(address token, uint amount1, uint amount2) public {
        require(amount1 != 0);
        require(amount2 != 0);
        require(Token(etxAddress).transferFrom(msg.sender, this, 0));
        assert(Token(etxAddress).balanceOf(this) >= amount1);
        uint fee = calculateFee(amount1, makeFee);
        sellOrderBalances[encodeTokenPair(token, amount1)] = safeAdd(sellOrderBalances[encodeTokenPair(token, amount1)], amount2);
        assert(Token(token).transferFrom(msg.sender, this, amount1));
        emit Make(encodeTokenPair(token, amount1), msg.sender, amount1, amount2, fee);
    }
    function encodeTokenPair(address token1, uint amount1) pure internal returns (bytes32) {
        return sha256(this, token1, amount1);
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function changeFeeAccount(address newFeeAccount) public onlyAdmin {
        feeAccount = newFeeAccount;
    }
    function feeFromTotalCost(uint amount1, uint amount2) public view returns (uint) {
        uint makeFeeAmount1 = SafeMath.div(SafeMath.mul(amount1,makeFee),1 ether);
        uint takeFeeAmount1 = SafeMath.sub(amount1,makeFeeAmount1);

        uint makeFeeAmount2 = SafeMath.div(SafeMath.mul(amount2,makeFee),1 ether);
        uint takeFeeAmount2 = SafeMath.sub(amount2,makeFeeAmount2);

        return SafeMath.add(takeFeeAmount1,takeFeeAmount2);
    }
    function takeBuyOrder(address tokenPair, uint amount1, uint amount2, uint maxAmount2, address seller) public {
        require(amount1 != 0);
        require(amount2 != 0);
        require(maxAmount2 != 0);
        uint fee = calculateFee(amount1, makeFee);
        uint feePaidByTaker = fee / amount1;
        uint feePaidByMaker = calculateFee(feePaidByTaker, takeFee);
        uint amount2Received = amount2 - feePaidByTaker;
        require(buyOrderBalances[tokenPair] >= amount2Received);
        uint amount1ToPay = calculateFee(amount1, takeFee);
        uint amount1Available = calculateFee(amount1, makeFee);
        if (amount1ToPay < amount1Available) {
            amount1ToPay = amount1Available;
        }
        require(etxAddress.call.value(amount1ToPay)(tokenPair));
        assert(etxAddress.balance >= amount1ToPay);
        if (amount1ToPay < amount1Available) {
            uint amountToSendBack = amount1Available - amount1ToPay;
            seller.transfer(amountToSendBack);
        }
        uint amount2ToSend = amount2Received + feePaidByMaker;
        assert(amount2ToSend <= buyOrderBalances[tokenPair]);
        buyOrderBalances[tokenPair] -= amount2ToSend;
        assert(!seller.send(amount2ToSend));
        uint amount1ToSend = amount1ToPay - feePaidByMaker;
        assert(amount1ToSend > 0);
        feeAccount.transfer(amount1ToSend);
        emit Take(tokenPair, msg.sender, seller, amount1, amount2, feePaidByMaker);
    }
    function changeAdmin(address newAdmin) public onlyAdmin {
        admin = newAdmin;
    }
    function changeLastFreeBlock(uint blockNumber) public onlyAdmin {
        require(blockNumber <= block.number + 100);
        lastFreeBlock = blockNumber;
    }
    function calculateFeeForAccount(uint amount1, uint amount2, address holder) public view returns (uint) {
        if (SafeMath.mul(holder.balanceOf(etxAddress), SafeMath.div(amount1, SafeMath.add(amount1, amount2))) > 0) {
            return 0;
        } else if (block.number <= lastFreeBlock) {
            return 0;
        } else {
            return calculateFee(amount1, amount2);
        }
    }
    function changeETXAddress(address newETXAddress) public onlyAdmin {
        require(block.number > Token(etxAddress).totalSupply());
        etxAddress = newETXAddress;
    }
    function cancelAllSellOrders(address tokenAddress, uint amount1, uint amount2) public {
        bytes32 hash = keccak256(abi.encodePacked(tokenAddress, amount1, amount2, msg.sender));
        uint balance = sellOrderBalances[hash];
        sellOrderBalances[hash] = 0;
        Token(tokenAddress).transfer(msg.sender, balance);
        emit Take(hash, msg.sender, tokenAddress, amount1, amount2, 0);
    }
    function feeFromTotalCostForAccount(uint totalCost, uint amount1, address sender) public view returns (uint) {
        if (SafeMath.add(totalCost, amount1) != totalCost + amount1) return 0;
        if (block.number <= lastFreeBlock) return 0;
        return calculateFee(amount1, totalCost);
    }
    function changeTakeFee(uint _takeFee) public onlyAdmin {
        if (_takeFee < takeFee) revert();
        takeFee = _takeFee;
    }
}
