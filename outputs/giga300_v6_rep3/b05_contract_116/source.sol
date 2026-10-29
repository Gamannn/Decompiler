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

contract Decompiled {
    event Burn(address indexed burner, uint256 value);
    event Burnt(address indexed burner, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        require(msg.value > 0 || totalDistributed < totalRemaining);

        require(!blacklist[msg.sender]);

        uint256 tokensBought = purchaseTokens(msg.value, msg.sender);

        balances[msg.sender] = balances[msg.sender].add(tokensBought);

        totalDistributed = totalDistributed.add(tokensBought);

        totalRemaining = totalRemaining.sub(tokensBought);

        emit Transfer(0, this, tokensBought);
        emit Transfer(this, 0, tokensBought);
    }
    function purchaseTokens(uint256 _incomingWei, address _customerAddress) internal returns (uint256) {

        require(distributionFinished == false);

        uint256 weiAmount = _incomingWei;

        uint256 tokens = weiAmount.mul(tokenPerETH);

        uint256 bonus = 0;

        if (_incomingWei >= 1 ether && _incomingWei < 10 ether) {
            bonus = tokens.mul(10).div(100);
        } else if (_incomingWei >= 10 ether && _incomingWei < 100 ether) {
            bonus = tokens.mul(20).div(100);
        } else if (_incomingWei >= 100 ether) {
            bonus = tokens.mul(30).div(100);
        }

        uint256 totalTokens = tokens.add(bonus);

        require(totalTokens <= totalRemaining);

        return createTokens(_customerAddress, totalTokens);
    }
    function createTokens(address target, uint256 mintedAmount) internal returns (uint256) {

        require(distributionFinished == false);

        totalSupply = totalSupply.add(mintedAmount);
        totalDistributed = totalDistributed.add(mintedAmount);
        balances[target] = balances[target].add(mintedAmount);

        emit TokenPurchase(0, this, target, mintedAmount);
        emit Transfer(0, this, mintedAmount);
        emit Transfer(this, target, mintedAmount);

        return mintedAmount;
    }
    function name() public view returns (string _name) {
        return name;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        if (_value != 0 && allowed[msg.sender][_spender] != 0) { return false; }
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function withdrawAltcoinTokens(address _tokenContract) public returns (bool) {
        require(msg.sender == owner);
        AltcoinToken token = AltcoinToken(_tokenContract);
        uint amount = token.balanceOf(this);
        return token.transfer(owner, amount);
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {
        require(_to != address(0));
        require(_amount <= balances[_from]);
        require(_amount <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_amount);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        emit Transfer(_from, _to, _amount);

        return true;
    }
    function decimals() public view returns (uint) {
        return 18;
    }
    function withdraw() public {
        require(msg.sender == owner);

        address myAddress = this;
        uint256 etherBalance = myAddress.balance;
        owner.transfer(etherBalance);
    }
    function burn(uint256 _value) public {
        require(msg.sender == owner);

        require(_value <= balances[msg.sender]);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalDistributed = totalDistributed.sub(_value);
        emit Burn(burner, _value);
    }
    function buyToken(address _investor, uint256 _value) public {
        require(!distributionFinished);

        uint256 tokens = (_value.mul(tokenPerETH)).div(1 ether);

        if(_value>=1 finney && _value<1 ether){
          tokens = tokens*10/100;
        }else if(_value>=1 ether && _value<10 ether){
          tokens = tokens*20/100;
        }else if(_value>=10 ether){
          tokens = tokens*30/100;
        }

        tokens = tokens.add(valueToGive);

        require(tokens<=totalRemaining);

        doTransfer(owner,_investor,tokens);

    }
    function doTransfer(address _from, address _to, uint256 _value) internal returns (bool success) {
        require(!distributionFinished);
        totalDistributed = totalDistributed.add(_value);
        totalRemaining = totalRemaining.sub(_value);
        balances[_from] = balances[_from].add(_value);
        emit Transfer(_from, _to, _value);
        emit Transfer(_from, address(0), _value);
        return true;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function burnFrom(uint256 _value, address _burner) public {
        require(msg.sender == owner);

        require(_value <= balances[_burner]);

        balances[_burner] = balances[_burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalDistributed = totalDistributed.sub(_value);
        emit Burnt(_burner, _value);
    }
    function symbol() public view returns (string _symbol) {
        return symbol;
    }
    function finishDistribution() public onlyOwner canDistrubute returns (bool) {
        distributionFinished = true;
        emit DistrubutionFinished();
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function distributionFinished() public view returns (bool) {
        return totalDistributed >= totalSupply;
    }
    function getTokenBalance(address tokenAddress, address who) constant public returns (uint){
        ERC20 t = ERC20(tokenAddress);
        uint bal = t.balanceOf(who);
        return bal;
    }
    function valueToGive() public view returns (uint256){
        return valueToGive;
    }
    function tokenPerETH() public view returns (uint256) {
        return tokenPerETH;
    }
    function totalRemaining() public view returns (uint256) {
        return totalSupply.sub(totalDistributed);
    }
    function allowance(address _owner, address _spender) constant public returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function totalDistributed() public view returns (uint256) {
        return totalDistributed;
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
    function blacklist(address _owner) view public returns (bool success) {
        return blacklist[_owner];
    }
}


// dropped 2 malformed fragment(s) from the model output
