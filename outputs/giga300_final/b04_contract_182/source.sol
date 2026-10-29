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

contract Vitalik2X {
    using SafeMath for uint256;
    string public constant name = "Vitalik2X";
    string public constant symbol = "V2X";
    uint256 public constant decimals = 18;
    uint256 public constant multiplier = 10**decimals;
    uint256 public totalSupply = 1000000000*multiplier;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    address public owner;
    uint256 public creationBlock;
    uint256 public constant ethSliceCap = 1 ether;
    uint256 public mainPotETHBalance;
    uint256 public mainPotTokenBalance;
    mapping(address => uint256) public tokenSliceAmount;
    mapping(address => uint256) public ethSliceAmount;
    mapping(address => uint256) public ethSlicePercentage;
    mapping(address => uint256) public tokenSlicePercentage;
    mapping(address => uint256) public blockLockOf;
    mapping(address => bool) public accountLocked;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _amount) public returns (bool success) {
        require(_spender != address(0));
        require((allowed[msg.sender][_spender] == 0) || (_amount == 0));

        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {
    	require(block.number >= blockLockOf[_from]);
    	require(_from != 0x0);
    	require(_to != 0x0);
    	require(_to != this);

    	balances[_to] = balances[_to].add(_amount);
    	balances[_from] = balances[_from].sub(_amount);
    	allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_amount);
    	emit Transfer(_from, _to, _amount);
    	return true;
    }
    function buyTokensFromPot() payable public returns (uint256) {
        require(msg.value > 0);
        uint256 tokensBought = ethToTokens_(msg.value);

        require(tokensBought <= tokenSliceCap());
        require(mainPotETHBalance < ethSliceCap());

        mainPotETHBalance = mainPotETHBalance.add(msg.value);
        mainPotTokenBalance = mainPotTokenBalance.add(tokensBought);
        balances[this] = balances[this].add(tokensBought);
        balances[msg.sender] = balances[msg.sender].sub(tokensBought);

        Transfer(this, msg.sender, tokensBought);
        Approval(msg.sender, this, tokensBought);
    }
    function ethToTokens_(uint256 _eth) internal view returns (uint256) {
        uint256 _tokensReceived = _eth.mul(100).div((mainPotETHBalance.mul(100)).div(totalSupply));

        return _tokensReceived;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function withdrawToken(address _tokenContractAddress) external onlyOwner {
    	require(_tokenContractAddress != address(this));
    	ERC20 token = ERC20(_tokenContractAddress);
    	uint256 amount = token.balanceOf(this);
    	token.transfer(owner, amount);
    }
    function sellTokensToPot(uint256 _amount) public returns(bool success){
        require(_amount<=balances[this]);
        require(super.transfer(this,_amount));
        mainPotTokenBalance=mainPotTokenBalance.add(_amount);
        mainPotETHBalance=mainPotETHBalance.sub(tokenSliceAmount[this]);
        tokenSliceAmount[msg.sender]=tokenSliceAmount[msg.sender].add(tokenSliceAmount[this]);
        emit Transfer(this,msg.sender,_amount);
        return true;
    }
    function donateTokensToMainPot(uint256 _amount) public returns(bool success){
        require(_amount > 0 && _amount <= balances[msg.sender]);
        mainPotTokenBalance = mainPotTokenBalance.add(_amount);
        Transfer(msg.sender, this, _amount);
        return true;
    }
    function donateETHToMainPot() payable public returns(bool){
        require(msg.value > 0);
        mainPotETHBalance = mainPotETHBalance.add(msg.value);
        emit Transfer(0, msg.sender, msg.value);
        return true;
    }
    function transfer(address _to, uint256 _amount) public returns (bool success) {
        require(block.number >= blockLockOf[msg.sender]);
        if(_to == this){
            msg.sender;
            require(balances[msg.sender] >= _amount);

            uint256 lockTime = block.number + 10000;
            if(blockLockOf[msg.sender] < lockTime){
                blockLockOf[msg.sender] = lockTime;
            }
            totalSupply = totalSupply.add(_amount);
            balances[msg.sender] = balances[msg.sender].sub(_amount);
        } else {
            require(accountLocked[_to]==false);
            require(super.transfer(_to,_amount));
        }
        return true;
    }
    function tokenSliceCap() public view returns (uint256) {
        return mainPotTokenBalance.div(ethSliceCap.mul(10));
    }
    function transfer(address _to, uint256 _value, bytes _data) public returns (bool success) {
        require(_to != address(this));
        require(!accountLocked[msg.sender]);

        require(transferInternal(msg.sender, _to, _value));

        if (_to.call.value(0)(this, _data)) {
            return true;
        } else {
            revert();
        }
    }
    function transferInternal(address _from, address _to, uint256 _value) internal returns (bool success) {
        require(block.number >= creationBlock.add(7 days));

        if (_to == address(this)) {
            require(accountLocked[msg.sender] == false);

            require(balances[msg.sender].sub(_value) >= balances[msg.sender]);
            balances[0] = balances[0].add(_value);
            balances[msg.sender] = balances[msg.sender].sub(_value);

            Transfer(0, msg.sender, _value);
        } else {
            require(super.transferInternal(_from, _to, _value));
        }

        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function withdrawETH() external onlyOwner {
        owner.transfer(this.balance.sub(mainPotETHBalance));
    }
}

