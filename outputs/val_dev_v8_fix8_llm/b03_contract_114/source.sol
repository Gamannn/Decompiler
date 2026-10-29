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

interface IERC20 {
    function transfer(address recipient, uint256 amount) external returns (bool);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface SparkleInterface {
  function burn(uint amount) external returns(bool success);
}

contract DETH {
    function buySparkle() internal { }
    using SafeMath for uint256;
    string public name = "DETH";
    string public symbol = "DETH";
    uint8 public decimals = 18;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public totalSupply = 0;
    uint256 public totalDead = 0;
    address payable private _owner;
    address payable private _minter;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == _owner);
      _;
    }
    modifier onlyMinter() {
      require(msg.sender == _minter);
      _;
    }

    function approve(address spender, uint256 amount) external returns (bool success) {
      _approve(msg.sender, spender, amount);
      return true;
    }
    function _approve(address owner, address spender, uint256 amount) internal {
      require(owner != address(0), "ERC20: approve from the zero address");
      require(spender != address(0), "ERC20: approve to the zero address");

      allowance[owner][spender] = amount;
      emit Approval(owner, spender, amount);
    }
    function transferFrom(address from, address to, uint256 value) external returns (bool success) {
      _transfer(from, to, value);

      balanceOf[from] = balanceOf[from].sub(value, "SafeMath: subtraction overflow");
      return true;
    }
    function _transfer(address from, address to, uint256 value) internal {
        require(from != address(0), "ERC20: transfer from the zero address");
        require(to != address(0), "ERC20: transfer to the zero address");

        balanceOf[from] = balanceOf[from].sub(value);
        balanceOf[to] = balanceOf[to].add(value);
        emit Transfer(from, to, value);
    }
    function increaseAllowance(address spender, uint256 addedValue) public returns (bool success) {
      allowance[msg.sender][spender] = allowance[msg.sender][spender].add(addedValue);
      return true;
    }
    function mintDeth() public payable returns(bool success) {
      require(_msgSender() == _minter);

      uint256 amount = msg.value.mul(1 ether).div(1000000000000000000);

      _mint(_msgSender(), amount);

      return true;
    }
    function _msgSender() internal view returns (address payable sender) {
      return msg.sender;
    }
    function _mint(address account, uint256 amount) internal {
        require(account != address(0), "ERC20: mint to the zero address");

        totalSupply = totalSupply.add(amount);
        balanceOf[account] = balanceOf[account].add(amount);
        emit Transfer(address(this), account, amount);
    }
    function withdrawSparkle(uint256 _value) public onlyOwner returns (bool success){
      IERC20(_minter).transfer(_owner, _value);
      return true;
    }
    function decreaseAllowance(address spender, uint256 subtractedValue) public returns (bool success) {
      _approve(msg.sender, spender, allowance[msg.sender][spender].sub(subtractedValue, "SafeMath: subtraction overflow"));
      return true;
    }
    function transfer(address to, uint256 value) external returns (bool success) {
      _transfer(msg.sender, to, value);
      return true;
    }
    function sellSparkle(uint256 amount) public onlyOwner() returns (bool success) {
      SparkleInterface sparkleContract = SparkleInterface(_minter);
      bool result = sparkleContract.burn(amount);

      _owner.transfer(address(this).balance);

      return result;
    }
    function () external payable {
      buySparkle();
    }
}


// dropped 1 malformed fragment(s) from the model output
