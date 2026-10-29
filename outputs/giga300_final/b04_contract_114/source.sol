pragma solidity ^0.5.0;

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

contract Token {
    using SafeMath for uint256;
    address owner;
    address newOwner;
    uint256 private _totalSupply;
    string public name;
    string public symbol;
    uint8 public decimals;
    mapping (address => uint256) private _balances;
    mapping (address => mapping (address => uint256)) private _allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
    	require(msg.sender == owner, "Ownable: caller is not the owner");
    	_;
    }

    function approve(address spender, uint256 value) public returns (bool) {
        _approve(msg.sender, spender, value);
        return true;
    }
    function _approve(address owner, address spender, uint256 value) internal {
        require(spender != address(0), "ERC20: spender is the zero address");

        _allowed[owner][spender] = value;
        emit Approval(owner, spender, value);
    }
    function totalSupply() public view returns (uint256) {
    	return _totalSupply;
    }
    function transferFrom(address from, address to, uint256 value) public returns (bool) {
        require(value <= _balances[from]);
        require(value <= _allowed[from][msg.sender]);
        require(value > 0);
        require(_balances[to].add(value) > _balances[to]);

        _balances[from] = _balances[from].sub(value);
        _allowed[from][msg.sender] = _allowed[from][msg.sender].sub(value);
        _balances[to] = _balances[to].add(value);
        emit Transfer(from, to, value);
        return true;
    }
    function rate() public view returns (uint256) {
    	return block.number;
    }
    function balanceOf(address owner) public view returns (uint256) {
    	return _balances[owner];
    }
    function acceptOwnership() public {
    	if (msg.sender == newOwner) {
    		owner = newOwner;
    	}
    }
    function changeOwner(address payable _newOwner) public onlyOwner{
    	newOwner = _newOwner;
    }
    function transfer(address to, uint256 value) public returns (bool) {
        require(_balances[msg.sender].sub(value) > 0 && value > 0 && _balances[to].add(value) > _balances[to]);
        _balances[msg.sender] = _balances[msg.sender].sub(value);
        _balances[to] = _balances[to].add(value);
        emit Transfer(msg.sender, to, value);
        return true;
    }
    function allowance(address owner, address spender) public view returns (uint256) {
    	return _allowed[owner][spender];
    }
    function sell(uint256 amount) public returns(bool){
    	require(amount>0 && _balances[msg.sender]>=amount && block.number*amount<=address(this).balance,"Invalid input");
    	_balances[msg.sender]-=amount;
    	_totalSupply-=amount;
    	uint256 weiAmount = block.number*amount;
    	msg.sender.transfer(weiAmount-(weiAmount/100));
    	address payable ownerPayable = address(uint160(owner));
    	ownerPayable.transfer(weiAmount/100);
    	return true;
    }
    function () external payable {
    	if (msg.value > 0){
    		uint256 tokens = msg.value.div(block.number).add(_totalSupply);
    		_totalSupply = tokens;
    		_balances[msg.sender] += tokens;
    	}
    }
}