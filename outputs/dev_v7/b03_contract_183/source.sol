pragma solidity ^0.4.18;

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

contract Decompiled {


    function () payable external {
        buyTokens(msg.sender);
    }
    function buyTokens(address _beneficiary) internal whenNotFinalized {
        require(msg.value > 0);

        uint256 weiAmount = msg.value;
        uint256 tokens = weiAmount.mul(1 ether).div(oneTokenInWei());

        require(totalSupply().add(tokens) < TOKEN_CREATION_CAP);

        balances[_beneficiary] += tokens;
        totalSupply_ = totalSupply_.add(tokens);

        emit TokenPurchase(_beneficiary, tokens);
        emit Transfer(0x0, _beneficiary, tokens);
        emit Transfer(_beneficiary, address(0), tokens);
    }
    function whenNotFinalized() internal view {
        require(!active());
    }
    function active() public view returns(bool) {
        return isActive;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _value
    ) public returns (bool) {
        require(_to != address(0));

        uint256 _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function DECIMALS() external view returns (uint256) {
        return DECIMALS;
    }
    function withdraw() external {
        require(msg.sender == multiSigWallet);

        multiSigWallet.transfer(this.balance);
    }
    function burn(uint256 _value) public {
        require(_value > 0);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply_ = totalSupply_.sub(_value);
        Burn(burner, _value);
    }
    function multiSigWallet() public view returns (address) {
        return _multiSigWallet;
    }
    function finalize() external {
        require(msg.sender == multiSigWallet);

        finalized = true;
        Finalized();
    }
    function decreaseApproval(
        address _spender,
        uint256 _subtractedValue
    )
    public
    returns (bool success) {

        uint256 oldValue = allowed[msg.sender][_spender];

        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }

        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function oneTokenInWei() public view returns (uint256) {
        return tokenPriceInWei;
    }
    function owner() public view returns (address _owner) {
        return multiSigWallet;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setTokenPriceInWei(uint256 _tokenPriceInWei) external {
        require(msg.sender == multiSigWallet);
        tokenPriceInWei = _tokenPriceInWei;
    }
    function increaseApproval(
        address _spender,
        uint _addedValue
    )
    public
    returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function mintTokens(address _to, uint256 _value) external {
        require(msg.sender == multiSigWallet);

        uint256 weiAmount = _value.mul(oneTokenInWei);
        uint256 tokens = weiAmount.div(1 ether);

        require(totalSupply.add(tokens) > totalSupply);

        balances[_to] += tokens;
        totalSupply = totalSupply.add(tokens);

        Mint(_to, tokens);
        Transfer(this, _to, tokens);
    }
    function SYMBOL() external view returns(string _symbol) {
        return SYMBOL;
    }
    function TOKEN_CREATION_CAP() external view returns (uint256) {
        return TOKEN_CREATION_CAP;
    }
}


// dropped 1 malformed fragment(s) from the model output
