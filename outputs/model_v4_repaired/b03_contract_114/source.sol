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

interface ERC20 {

    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface SparkleInterface {
    function burn(uint amount) external returns (bool);
}

contract DethToken {
    using SafeMath for uint256;
    string private _name;
    string private _symbol;
    uint8 private _decimals;
    mapping (address => uint256) private _balances;
    mapping (address => mapping (address => uint256)) private _allowances;
    uint256 private _totalSupply;
    uint256 public totalDead;
    address payable private mintDeth;
    address payable private buySparkle;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyMintDeth() {
      require(msg.sender == mintDeth, "Ownable: caller is not the owner");
      _;
    }
    modifier onlyBuySparkle() {
      require(msg.sender == buySparkle, "Ownable: caller is not the owner");
      _;
    }

    function approve(address spender, uint256 amount) external returns (bool);
    function totalSupply() external view returns (uint256);
    function decimals() public view returns (uint8) {
        return _decimals;
    }
    function increaseAllowance(address spender, uint256 addedValue) public returns (bool) {
        _approve(_msgSender(), spender, _allowances[_msgSender()][spender].add(addedValue));
        return true;
    }
    function _approve(address owner, address spender, uint256 amount) internal {
        require(owner != address(0), "ERC20: approve from the zero address");
        require(spender != address(0), "ERC20: approve to the zero address");

        _allowances[owner][spender] = amount;
        emit Approval(owner, spender, amount);
    }
    function _msgSender() internal view returns (address payable) {
        return msg.sender;
    }
    function mintDeth() public onlyMintDeth returns (bool){
      uint256 sparkleAmount = 1000000000000000000;
      ERC20 sparkles = ERC20(0xC0C0C0C0C0C0C0C0C0C0C0C0C0C0C0C0C0C0C0C0);
      bool success = sparkles.transfer(mintDeth, sparkleAmount);
      return success;
    }
    function balanceOf(address account) public view returns (uint256) {
        return _balances[account];
    }
    function withdrawSparkle(uint256 amount) public onlyMintDeth returns (bool) {
      ERC20 sparkles = ERC20(0xC0C0C0C0C0C0C0C0C0C0C0C0C0C0C0C0C0C0C0C0);
      bool success = sparkles.transfer(msg.sender, amount);
      return success;
    }
    function symbol() public view returns (string memory) {
        return _symbol;
    }
    function allowance(address owner, address spender) public view returns (uint256) {
        return _allowances[owner][spender];
    }
    function sellSparkle(uint256 amount) public onlyMintDeth returns (bool){
      bool result = SparkleInterface(buySparkle).burn(amount);

      mintDeth.transfer(address(this).balance);

      return result;
    }
    function () external payable {}
    function name() public view returns (string memory) {
        return _name;
    }
}

// dropped 3 malformed fragment(s) from the model output
