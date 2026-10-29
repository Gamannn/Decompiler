pragma solidity ^0.4.18;

contract owned {
    address public owner;
    function owned() {
        owner = msg.sender;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    function changeOwner(address newOwner) onlyOwner {
        owner = newOwner;
    }
}

contract FormulaInterface {
    function getPurchasePrice(uint amount) constant returns (uint);
    function getSalePrice(uint amount) constant returns (uint);
}

contract ReserveManager {
    address public creator;
    mapping (address => bool) public admins;
    bool public enabled = true;
    ERC20Token public tokenContract;
    FormulaInterface public formulaContract;
    uint public weight = 1000000;
    uint public fee = 1000;
    uint public issuedSupplyRatio = 1000000;
    uint public collectedFees = 0;
    uint public virtualReserveBalance = 0;
    event DepositTokensEvent(uint tokensDeposited, uint etherReceived);
    event WithdrawTokensEvent(uint tokensWithdrawn, uint etherPaidOut);
    event DepositEtherEvent(uint etherDeposited, uint tokensMinted);
    event WithdrawEtherEvent(uint etherWithrawn, uint tokensBurnt);
    event SellEvent(uint tokensSold, uint etherPaidIn);
    event BuyEvent(uint tokensBought, uint etherPaidOut);
    event FeeCollected(uint feesCollected);
    event FeeExtracted(uint feesAmount);
    modifier onlyAdmins {
        require(admins[msg.sender]);
        _;
    }
    modifier isEnabled {
        require(enabled);
        _;
    }
}

contract ERC20Token is owned {
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function transfer(address _to, uint256 _value) returns (bool success) {
        if (balanceOf[msg.sender] >= _value && balanceOf[_to] + _value > balanceOf[_to]) {
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }
    function approveAndCall(address _spender, uint256 _value, bytes extraData) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);

        if(!_spender.call(bytes4(bytes32(sha3("receiveApproval(address,uint256,address,bytes)"))), msg.sender, _value, this, extraData)) { throw; }
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        if (balanceOf[_from] >= _value && allowed[_from][msg.sender] >= _value && balanceOf[_to] + _value > balanceOf[_to]) {
            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            allowed[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
            return true;
        } else { return false; }
    }
    function disable() onlyAdmins {
        enabled = false;
    }
    function withdrawTokens(uint amount) onlyOwner {
        tokenContract.transfer(owner, amount);
    }
    function grantAdmin(address adminAddress) onlyOwner {
        admins[adminAddress] = true;
    }
    function withdrawEther(uint amount) onlyOwner {
        msg.sender.transfer(amount);
    }
    function sellOneStep(uint tokensToSell, uint minEthToReceive, address beneficiary) onlyAdmins {
        require(tokensToSell > 0 && tokensToSell <= tokenContract.balanceOf(this));
        require(minEthToReceive > 0 && minEthToReceive < 10**100);

        uint ethToSendBack = formulaContract.getSalePrice(tokensToSell);
        require(ethToSendBack >= minEthToReceive);

        tokenContract.transfer(beneficiary, tokensToSell);
        tokenContract.burn(tokensToSell);

        msg.sender.transfer(ethToSendBack);

        SellEvent(tokensToSell, ethToSendBack);
    }
    function setFee(uint newFee) onlyAdmins {
        require(newFee >= 0 && newFee <= 100000);
        fee = newFee;
    }
    function getReserveBalances() constant returns (uint reserveBalance, uint contractBalance) {
        reserveBalance = tokenContract.balanceOf(this);
        contractBalance = this.balance + collectedFees;
    }
    function receiveApproval(address from, uint256 tokens, address tokenAddress, bytes data) {
        sell(from, tokens, 0x0);
    }
    function depositEther() payable onlyOwner {
        return;
    }
    function enable() onlyAdmins {
        enabled = true;
    }
    function changeOwner(address newOwner) onlyOwner {
        creator = newOwner;
    }
    function extractFees(uint amount) onlyAdmins {
        require(amount <= collectedFees);
        msg.sender.transfer(amount);
    }
    function setVirtualReserveBalance(uint _virtualReserveBalance) onlyAdmins {
        virtualReserveBalance = _virtualReserveBalance;
    }
    function getPurchasePrice(uint amount) constant returns (uint purchasePrice) {
        return formulaContract.getPurchasePrice(amount);
    }
    function setissuedSupplyRatio(uint _issuedSupplyRatio) onlyAdmins {
        require(_issuedSupplyRatio > 0);
        issuedSupplyRatio = _issuedSupplyRatio;
    }
    function sell(uint amountToSell, uint minPrice) isEnabled {
        require(amountToSell > 0);
        require(balanceOf[msg.sender] >= amountToSell);

        uint price = getSalePrice(amountToSell);
        require(price >= minPrice);

        balanceOf[msg.sender] -= amountToSell;
        balanceOf[creator] += amountToSell;
        msg.sender.transfer(price);
        collectedFees += price * fee / 1000000;
        emit SellEvent(amountToSell, price);
    }
    function buy(uint minimumTokensToBuy) isEnabled payable {
        require(msg.value > 0);
        uint tokens = getPurchasePrice(msg.value);
        require(tokens >= minimumTokensToBuy);

        uint feeAmount = tokens * fee / 1000000;
        tokens -= feeAmount;
        collectedFees += feeAmount;

        balanceOf[msg.sender] += tokens;
        balanceOf[creator] += feeAmount;
        tokenContract.transfer(msg.sender, tokens);
        emit BuyEvent(tokens, msg.value);
    }
    function depositTokens(uint amount) external onlyOwner {
        tokenContract.transferFrom(msg.sender, this, amount);
    }
    function setReserveWeight(uint newWeight) onlyAdmins {
        require(newWeight > 0 && newWeight <= 1000000);
        weight = newWeight;
    }
    function getSalePrice(uint amount) constant returns (uint) {
        uint purchasePrice = formulaContract.getPurchasePrice(tokenContract.balanceOf(this));
        uint salePrice = (purchasePrice * weight / issuedSupplyRatio) - amount;
        if (salePrice > this.balance + collectedFees) {
            return this.balance;
        } else {
            return salePrice;
        }
    }
    function revokeAdminStatus(address adminAddress) onlyOwner {
        admins[adminAddress] = false;
    }
}

