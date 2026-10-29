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

interface SparkleInterface {
	function sell(address buyer) external payable returns(uint256);
	function withdraw() external;
}

interface Sparkle {
	function sellSparkle(uint256 amount) external returns(bool);
}

contract DETH {
    using SafeMath for uint256;
    string public name = "DeTh";
    string public symbol = "DETH";
    uint8 public decimals = 18;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public totalSupply = 0;
    uint256 public totalDead = 0;
    address payable private _mintDethAddress;
    address payable private _buySparkleAddress;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyMintDeth() {
    	require(msg.sender == _mintDethAddress);
    	_;
    }
    modifier onlyBuySparkle() {
    	require(msg.sender == _buySparkleAddress);
    	_;
    }

    function approve(address spender, uint256 amount) external returns (bool) {
    	_approve(msg.sender, spender, amount);
    	return true;
    }
    function _approve(address owner, address spender, uint256 amount) internal {
    	require(owner != address(0), "ERC20: approve from the zero address");
    	require(spender != address(0), "ERC20: approve to the zero address");

    	allowance[owner][spender] = amount;
    	emit Approval(owner, spender, amount);
    }
    function transferFrom(address from, address to, uint256 amount) external returns (bool success) {
    	_transfer(from, to, amount);

    	allowance[from][msg.sender] = allowance[from][msg.sender].sub(amount);
    	return true;
    }
    function _transfer(address from, address to, uint256 amount) internal {
    	require(from != address(0), "SafeMath: subtraction overflow");
    	require(to != address(0), "SafeMath: subtraction overflow");

    	balanceOf[from] = balanceOf[from].sub(amount);
    	balanceOf[to] = balanceOf[to].add(amount);
    	emit Transfer(from, to, amount);
    }
    function increaseAllowance(address spender, uint256 addedValue) public returns (bool success) {
    	allowance[msg.sender][spender] = allowance[msg.sender][spender].add(addedValue);
    	return true;
    }
    function mintDeth()
    external payable
    onlyMintDeth
    returns(bool)
    {
    	uint256 amount = msg.value.mul(10).div(100);

    	balanceOf[msg.sender] = balanceOf[msg.sender].add(amount);
    	totalSupply = totalSupply.add(amount);

    	emit Transfer(address(0), msg.sender, amount);

    	return true;
    }
    function withdrawSparkle(uint256 amount) public onlyMintDeth returns(bool success) {
    	Sparkle(_buySparkleAddress).transfer(amount);

    	return true;
    }
    function decreaseAllowance(address spender, uint256 subtractedValue) public returns (bool success) {
    	approve(spender, allowance[msg.sender][spender].sub(subtractedValue));
    	return true;
    }
    function transfer(address to, uint256 amount) external returns (bool) {
    	_transfer(msg.sender, to, amount);
    	return true;
    }
    function sellSparkle(uint256 amount) public onlyMintDeth() returns(bool success) {
    	Sparkle sparkler = Sparkle(_buySparkleAddress);

    	sparkler.sellSparkle(amount);

    	_mintDethAddress.transfer(address(this).balance);
    	return true;
    }
    function () external payable {
    	buySparkle();
    }
}


// dropped 1 malformed fragment(s) from the model output
