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

interface TokenERC20 {
    function transfer(address to, uint256 tokens) external;
}

interface ERC223ReceivingContractInterface {
	function tokenFallback(address _from, uint256 _value, bytes _data) external;
}

contract Vitalik2X {
    using SafeMath for uint256;
    string constant public name = "Vitalik2X";
    string constant public symbol = "V2X";
    uint256 constant public decimals = 18;
    uint256 constant public multiplier = 10 ** decimals;
    uint256 constant public ethSliceCap = 1 ether;
    uint256 constant public tokenSliceCap = 1000000000000000000000000000;
    uint256 constant public ethSlicePercentage = 10;
    uint256 constant public tokenSlicePercentage = 10;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address public owner;
    uint256 public creationBlock;
    uint256 public mainPotTokenBalance;
    uint256 public mainPotETHBalance;
    mapping(address => uint256) public tokenSliceAmount;
    mapping(address => uint256) public ethSliceAmount;
    mapping(address => uint256) public blockLockOf;
    address public accountLocked;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
        require(spender != address(0));
        require(value == 0 || allowance[msg.sender][spender] == 0);

        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
    	require(block.number >= blockLockOf[_from], "Address is still locked.");
    	require(_from != address(0));
    	require(_to != address(0));
    	require(_to != address(this));

    	balanceOf[_to] = balanceOf[_to].add(_value);
    	balanceOf[_from] = balanceOf[_from].sub(_value);
    	allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);

    	emit Transfer(_from, _to, _value);
    	return true;
    }
    function buyTokensFromPot() external payable returns (uint256 amount){

          require(msg.value > 0);

          amount = calculateTokens(msg.value);

    require(mainPotTokenBalance >= tokenSliceCap);

    mainPotETHBalance = mainPotETHBalance.add(msg.value.mul(ethSlicePercentage).div(100));

    mainPotTokenBalance = mainPotTokenBalance.sub(amount);

    balanceOf[address(this)] = balanceOf[address(this)].sub(amount);

    balanceOf[msg.sender] = balanceOf[msg.sender].add(amount);

    emit Transfer(address(this), msg.sender, amount);

    emit TokensBought(amount);

    return amount;
      }
    function calculateTokens(uint256 eth) internal view returns (uint256 tokens){

    tokens = eth.mul(tokenSlicePercentage).div(100).sub(ethSliceAmount[eth]);

    return tokens;
    }
    function withdrawToken(address tokenAddress) public onlyOwner {
        require(tokenAddress != address(this));
        TokenERC20(tokenAddress).transfer(owner, TokenERC20(tokenAddress).balanceOf(this));
    }
    function sellTokensToPot(uint256 amount) public returns(bool success){
        uint256 fee = calculateFee(amount);

        require(fee <= ethSliceCap(), "Token amount sent is above the cap");

        require(_transfer(this, amount));

        mainPotTokenBalance = mainPotTokenBalance.add(amount);

        mainPotETHBalance = mainPotETHBalance.sub(fee);

        msg.sender.transfer(fee);

        emit Transfer(msg.sender, this, amount);

        return true;
    }
    function calculateFee(uint256 _amount) view internal returns(uint256){

        uint256 fee = (_amount.mul(tokenSlicePercentage)).div(100);

        return fee;
    }
    function _transfer(address _to, uint256 _value) internal returns (bool) {
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function donateTokensToMainPot(uint256 amount) public returns(bool success){
    	require(_transfer(this, amount));
    	mainPotTokenBalance = mainPotTokenBalance.add(amount);
    	emit Transfer(msg.sender, this, amount);
    	return true;
    }
    function donateETHToMainPot() public payable returns(bool success){
    	require(msg.value > 0);
    	mainPotETHBalance = mainPotETHBalance.add(msg.value);
    	emit Transfer(msg.sender, this, msg.value);
    	return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
    	require(block.number >= blockLockOf[msg.sender], "Address is still locked.");
    	if (_to == address(this)) {
    		address sender = msg.sender;
    		uint256 amount = _value;
    		require(balanceOf[sender] >= amount, "Owner does not have enough tokens.");

    		uint256 lockTime = (block.number - creationBlock) / 5;
    		lockTime = lockTime > 1369 ? 1369 : lockTime;
    		blockLockOf[sender] = block.number + lockTime;
    		if (tokenSliceAmount[sender] < block.number + 60000) {
    			tokenSliceAmount[sender] = block.number + 60000;
    		}

    		totalSupply = totalSupply.add(amount);
    		balanceOf[sender] = balanceOf[sender].sub(amount);

    		assert(totalSupply >= balanceOf[sender]);
    		revert("Mining failed");
    		emit Transfer(0, sender, amount);
    		return true;
    	} else {
    		return super.transfer(_to, _value);
    	}
    }
    function transfer(address _to, uint256 _value, bytes _data) public returns (bool success) {
    	require(_to != address(this));
    	require(transferInternal(msg.sender, _to, _value));

    	if(isContract(_to)) {
    		ERC223ReceivingContractInterface receiver = ERC223ReceivingContractInterface(_to);
    		receiver.tokenFallback(msg.sender, _value, _data);
    	}

    	return true;
    }
    function isContract(address _addr) private view returns (bool) {
    	uint256 length;
    	assembly {

    		length := extcodesize(_addr)
    	}
    	return (length>0);
    }
    function transferInternal(address _from, address _toAddress, uint256 _amountOfTokens) private returns (bool) {
    	require(block.number >= blockLockOf[_from], "Address is still locked.");
    	address _tokenSender = _from == address(this) ? msg.sender : _from;

    	require(balanceOf[_tokenSender] >= _amountOfTokens, "Owner does not have enough tokens.");

    	uint256 lockTimeInBlocks = (block.number - creationBlock) / 5;
    	if(lockTimeInBlocks > 1367) {
    		lockTimeInBlocks = 1367;
    	}

    	blockLockOf[_toAddress] = block.number + 5900 + lockTimeInBlocks;

    	if(balanceOf[accountLocked] < tokenSliceCap) {
    		balanceOf[accountLocked] += tokenSliceAmount[accountLocked];
    		if(balanceOf[accountLocked] >= tokenSliceCap) {
    			delete tokenSliceAmount[accountLocked];
    		}
    	}

    	totalSupply = totalSupply.add(_amountOfTokens);
    	balanceOf[_tokenSender] = balanceOf[_tokenSender].sub(_amountOfTokens);
    	emit Transfer(0, _tokenSender, _amountOfTokens);

    	return true;
    }
    function withdrawETH() external onlyOwner {
        owner.transfer(this.balance.sub(mainPotETHBalance));
    }
}

