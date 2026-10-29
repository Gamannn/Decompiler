pragma solidity ^0.4.24;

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

contract ERC20 {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function transfer(address _to, uint256 _value) public returns (bool success);
    function approve(address _spender, uint256 _value) public returns (bool success);
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining);
    function balanceOf(address _owner) public constant returns (uint256 balance);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function creator() public view returns (address) {
        return owner;
    }
    function enabled() public view returns(bool) {
        return !disabled;
    }
    function disable() external {
        require(msg.sender == owner || admins[msg.sender]);
        enabled = false;
    }
    function withdrawTokens(uint256 _amount) external onlyOwner {
        ERC20(tokenContract).transfer(msg.sender, _amount);
    }
    function grantAdmin(address admin) external {
        require(msg.sender == owner);
    }
    function withdrawEther(uint256 amount) external payable onlyOwner {
        msg.sender.transfer(amount);
    }
    function admins(address admin) public view returns(bool) {
        return adminMap[admin];
    }
    function tokenContract() public view returns(ERC20) {
        return ERC20(tokenAddress);
    }
    function formulaContract() public view returns (Formula) {
        return Formula(formulaAddress);
    }
    function sellOneStep(uint256 _amount, uint256 _minReturn, address _recipient) external payable {
        require(_amount > 0);

        uint256 _fee = (_amount.mul(fee)).div(10000);
        uint256 _taxedAmount = _amount.sub(_fee);

        uint256 _return = getSalePrice(_taxedAmount).sub(_fee);

        require(_return >= _minReturn);

        reserveToken.transfer(_recipient, _amount);

        feesCollected = feesCollected.add(_fee);

        emit Sell(msg.sender, _amount, _return);
    }
    function setFee(uint256 _fee) external {
        require(msg.sender == owner || admins[msg.sender]);
        require(_fee >= 0 && _fee <= MAX_FEE);

        fee = _fee;
    }
    function getReserveBalances() public view returns (uint256 reserveTokenBalance, uint256 reserveEthBalance) {
        reserveTokenBalance = tokenContract().balanceOf(this);
        reserveEthBalance = this.balance.add(reserveEthBalance);
    }
    function virtualReserveBalance() public view returns (uint256) {
        return reserveBalance;
    }
    function receiveApproval(address _from, uint256 _amount, address _token, bytes _extraData) public {
        require(_token == address(tokenContract));
        tokenContract.transferFrom(_from, this, _amount);
    }
    function collectedFees() public view returns (uint256) {
        return fees;
    }
    function depositEther() external payable onlyOwner {}
    function weight() public view returns (uint256) {
        return reserveWeight;
    }
    function enable() external {
        require(msg.sender == owner || admins[msg.sender]);
        enabled = true;
    }
    function changeOwner(address newOwner) external {
        require(msg.sender == owner);
        owner = newOwner;
    }
    function extractFees(uint256 _amount) external {
        require(msg.sender != address(0));
        require(_amount <= fees);

        msg.sender.transfer(_amount);
    }
    function setVirtualReserveBalance(uint256 _virtualReserveBalance) external {
        require(admins[msg.sender] || msg.sender == owner);
        virtualReserveBalance = _virtualReserveBalance;
    }
    function issuedSupplyRatio() public view returns (uint256) {
        return issuedSupplyRatio_;
    }
    function getPurchasePrice(uint256 _eth) public view returns (uint256 tokensBought) {
        uint256 _reserve = reserveBalance();
        uint256 _weight = weight();

        uint256 _fee = (_eth.mul(fee())).div(MAX_FEE);

        uint256 _taxed_eth = _eth.sub(_fee);

        uint256 _before = _reserve.add(_eth);

        uint256 _tokens_added = _eth.mul(PRECISION).mul(_weight).div((_before.mul(2)).add(_eth));

        tokensBought = _tokens_added;

        uint256 _after = _reserve.add(_eth);

        uint256 _diff = _after.sub(_before);

        uint256 _dev_fee = _diff.mul(_weight).sub(_tokens_added);

        uint256 _admin_fee = _diff.sub(_tokens_added).sub(_dev_fee);

        feesCollected = feesCollected.add(_fee).add(_dev_fee).add(_admin_fee);

        reserveEthBalance = reserveEthBalance.add(_eth);

        reserveTokenBalance = reserveTokenBalance.add(tokensBought);
    }
    function setissuedSupplyRatio(uint256 _ratio) external {
        require(msg.sender == owner || admins[msg.sender]);
        require(_ratio > 0);

        issuedSupplyRatio = _ratio;
    }
    function sell(uint256 tokensToSell, uint256 minEthToReceive) public payable {
        require(tokensToSell > 0);

        uint256 ethBought = getSalePrice(tokensToSell);

        require(ethBought >= minEthToReceive);

        balances[msg.sender] = balances[msg.sender].sub(tokensToSell);
        balances[address(this)] = balances[address(this)].add(tokensToSell);

        emit Transfer(msg.sender, address(this), tokensToSell);

        msg.sender.transfer(ethBought);
    }
    function buy(uint256 _eth) public payable {
        require(_eth > 0);

        uint256 eth = _eth;

        uint256 fees = eth.mul(fee).div(10000);
        uint256 tokensBought = eth.sub(fees);

        uint256 reserve0BeforeFees = tokenContract().balanceOf(this);
        uint256 reserve1BeforeFees = address(this).balance;

        uint256 reserve0AfterFees = reserve0BeforeFees.add(tokensBought);
        uint256 reserve1AfterFees = reserve1BeforeFees.add(eth);

        uint256 reserve0Delta = reserve0AfterFees.sub(reserve0BeforeFees);
        uint256 reserve1Delta = reserve1AfterFees.sub(reserve1BeforeFees);

        uint256 reserve0DeltaMul = reserve0Delta.mul(PRECISION);
        uint256 reserve1DeltaDiv = reserve1Delta.div(PRECISION);

        uint256 reserve0DeltaMulDiv = reserve0DeltaMul.div(reserve0BeforeFees);
        uint256 reserve1DeltaDivMul = reserve1DeltaDiv.mul(reserve1BeforeFees);

        uint256 reserve0DeltaMulDivSub = reserve0DeltaMulDiv.sub(PRECISION);
        uint256 reserve1DeltaDivMulAdd = reserve1DeltaDivMul.add(PRECISION);

        uint256 priceImpactBuy = reserve0DeltaMulDivSub.mul(reserve1BeforeFees).div(reserve1DeltaDivMulAdd);

        uint256 maxPriceImpact = reserve0Delta.mul(PRECISION).mul(MAX_PRICE_IMPACT_DENOMINATOR).div((reserve0BeforeFees.add(tokensBought)).mul(PRECISION));

        require(priceImpactBuy < maxPriceImpact);

        uint256 adminFee = fees.mul(adminFeePercent).div(10000);
        uint256 protocolFee = fees.mul(protocolFeePercent).div(10000);
        uint256 devFee = fees.mul(devFeePercent).div(10000);
        uint256 burnFee = fees.mul(burnFeePercent).div(10000);

        uint256 adminTokens = tokensBought.mul(adminFee).div(10000);
        uint256 protocolTokens = tokensBought.mul(protocolFee).div(10000);
        uint256 devTokens = tokensBought.mul(devFee).div(10000);
        uint256 burnTokens = tokensBought.mul(burnFee).div(10000);

        uint256 adminEth = eth.mul(adminFee).div(10000);
        uint256 protocolEth = eth.mul(protocolFee).div(10000);
        uint256 devEth = eth.mul(devFee).div(10000);
        uint256 burnEth = eth.mul(burnFee).div(10000);

        tokenContract().mint(owner(), adminTokens);
        tokenContract().mint(protocolAddress, protocolTokens);
        tokenContract().mint(devAddress, devTokens);
        tokenContract().burn(burnTokens);

        msg.sender.transfer(adminEth);
        protocolWallet.sendValue(protocolEth);
        devWallet.sendValue(devEth);
        burnWallet.sendValue(burnEth);

        emit Buy(msg.sender, tokensBought, eth, fees, adminTokens, protocolTokens, devTokens, burnTokens, adminEth, protocolEth, devEth, burnEth);
    }
    function depositTokens(uint256 _amount) external {
    	require(msg.sender == address(tokenContract));
    	tokenContract.transferFrom(msg.sender, this, _amount);
    }
    function fee() public view returns (uint256) {
        return fees;
    }
    function setReserveWeight(uint256 _weight) external {
        require(msg.sender == owner || admins[msg.sender]);
        require(_weight > 0 && _weight <= MAX_WEIGHT);

        weight = _weight;
    }
    function getSalePrice(uint256 amount) public view returns (uint256) {
        uint256 reserveBalance = tokenContract().balanceOf(this);
        uint256 fees = reserveBalance.mul(fee()) / MAX_FEE;
        uint256 salePrice = amount.sub(fees);

        return salePrice;
    }
    function revokeAdminStatus(address adminAddress) external {
        require(msg.sender == owner);
        admins[adminAddress] = false;
    }
}

