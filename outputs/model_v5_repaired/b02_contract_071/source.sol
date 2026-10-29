pragma solidity ^0.5.11;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "SafeMath: addition overflow");

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        return sub(a, b, "SafeMath: subtraction overflow");
    }

    function sub(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b <= a, errorMessage);
        uint256 c = a - b;

        return c;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b, "SafeMath: multiplication overflow");

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return div(a, b, "SafeMath: division by zero");
    }

    function div(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {

        require(b > 0, errorMessage);
        uint256 c = a / b;

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        return mod(a, b, "SafeMath: modulo by zero");
    }

    function mod(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b != 0, errorMessage);
        return a % b;
    }
}

interface IERC223Callback {
	function receiveApproval(address from, uint256 amount, address token, bytes calldata data) external;
}

contract EtherToken {
    using SafeMath for uint256;
    address payable public owner;
    string public name = "Ether Token";
    string public symbol = "ETH";
    uint8 public decimals = 18;
    uint256 constant DAY_IN_SECONDS = 86400;
    uint256 constant INITIAL_SUPPLY = 100000000 * 10 ** uint256(decimals);
    uint256 constant MIN_ETH = 0.001 ether;
    uint256 constant MAX_UINT = 2**256 - 1;
    uint256 public totalSupply = INITIAL_SUPPLY;
    uint256 public currentSupply = INITIAL_SUPPLY;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    uint256 public weiDeposited;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
    	require(msg.sender == owner);
    	_;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
    	allowance[msg.sender][spender] = value;

    	emit Approval(msg.sender, spender, value);

    	return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[_from] >= _value);
        require(allowance[_from][msg.sender] >= _value);
        require(_value > 0);

        uint256 tokens = tokensToWei(_value);
        tokens = SafeMath.sub(tokens, tokens.mul(32).div(100));
        _transfer(_from, _to, tokens);

        balanceOf[_from] = SafeMath.sub(balanceOf[_from], tokens);
        allowance[_from][msg.sender] = SafeMath.sub(allowance[_from][msg.sender], _value);

        return true;
    }
    function _transfer(address _from, address _to, uint256 _value) internal {

        require(_to != address(0), 'No burning allowed');
        require(_from != address(0), '0x0 address not allowed');

        balanceOf[_from] = SafeMath.sub(balanceOf[_from], _value);
        balanceOf[_to] = SafeMath.add(balanceOf[_to], _value);

        emit Transfer(_from, _to, _value);
    }
    function purchaseTokens() external payable {
        require(msg.value > 0);

        uint256 tokenBought = weiToTokens(msg.value);

        uint256 checkedSupply = totalSupply.add(tokenBought);

        require(checkedSupply <= totalSupply, "Cannot exceed max supply");

        if (tokenBought <= 0) revert();

        emit Transfer(address(0), msg.sender, tokenBought);

        balanceOf[msg.sender] = balanceOf[msg.sender].add(tokenBought);
        currentSupply = currentSupply.add(tokenBought);
        weiDeposited = weiDeposited.add(msg.value);
    }
    function _totalSupply() public view returns (uint256) {
    	return totalSupply;
    }
    function weiToTokens(uint256 amount) public view returns (uint256) {
    	if (weiDeposited == 0 || currentSupply == 0) return amount;
    	if (weiDeposited != 0 && currentSupply == 0) return 0;
    	uint256 tokens = amount.mul(currentSupply).div(weiDeposited);
    	return tokens;
    }
    function tokensToWei(uint256 amount) public view returns (uint256) {
    	if(amount == 0 || weiDeposited == 0 || currentSupply == 0){
    		return 0;
    	}
    	return weiDeposited.mul(amount).div(currentSupply).sub(MIN_ETH);
    }
    function purchaseEth(uint256 _value) public {
        require(_value > 0);
        uint256 _tokens = weiToTokens(_value);

        require(_tokens > 0);

        emit Transfer(msg.sender, address(0), _value);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(balanceOf[msg.sender]);
        msg.sender.transfer(_tokens);
        weiDeposited = weiDeposited.sub(_value);
    }
    function _currentSupply() public view returns (uint256) {
    	return currentSupply;
    }
    function transfer(address to, uint256 amount) external returns (bool success) {
    	require(balanceOf[msg.sender] >= amount && amount > 0, 'Invalid amount');
    	require(to != address(0), 'Not a valid address');

    	uint256 tokens = weiToTokens(amount);

    	balanceOf[msg.sender] = balanceOf[msg.sender].sub(tokens);
    	balanceOf[to] = balanceOf[to].add(tokens);

    	emit Transfer(msg.sender, to, tokens);

    	return true;
    }
    function approveAndCall(address spender, uint256 value, bytes memory extraData) public returns (bool success) {
    	allowance[msg.sender][spender] = value;
    	emit Approval(msg.sender, spender, value);

    	IERC223Callback(spender).receiveApproval(msg.sender, value, address(this), extraData);
    	return true;
    }
    function sellAllTokens() public {
    	sellTokens(balanceOf[msg.sender]);
    }
    function sellTokens(uint256 amount) private {
    	require(amount > 0);
    	uint256 eth = weiToTokens(amount);
    	require(eth > 0);
    	emit Transfer(msg.sender, address(0), amount);
    	balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
    	currentSupply = currentSupply.sub(amount);
    	msg.sender.transfer(eth);
    	weiDeposited = weiDeposited.sub(eth);
    }
}
