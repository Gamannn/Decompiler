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
    function burn(uint amount) external returns(bool);
}

contract DethToken {
    using SafeMath for uint256;
    string private _name;
    string private _symbol;
    uint8 private _decimals;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public totalSupply;
    uint256 public totalDead;
    uint256 constant private SPARKLE_RATE = 1000000000000000000;
    address payable private owner;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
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
    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool success) {
      _transfer(sender, recipient, amount);

      allowance[sender][msg.sender] = allowance[sender][msg.sender].sub(amount, "ERC20: transfer amount exceeds allowance");

      return true;
    }
    function _transfer(address sender, address recipient, uint256 amount) internal {
      require(sender != address(0), "ERC20: transfer from the zero address");
      require(recipient != address(0), "ERC20: transfer to the zero address");

      balanceOf[sender] = balanceOf[sender].sub(amount, "SafeMath: subtraction overflow");
      balanceOf[recipient] = balanceOf[recipient].add(amount);
      emit Transfer(sender, recipient, amount);
    }
    function decimals() public view returns (uint8) {
        return _decimals;
    }
    function increaseAllowance(address spender, uint256 addedValue) public returns (bool) {
        allowance[msg.sender][spender] = allowance[msg.sender][spender].add(addedValue);
        return true;
    }
    function mintDeth() public payable returns(bool){
        require(msg.value >= 0.001 ether, 'Not enough ETH sent');
        uint256 sparkleAmount = msg.value.mul(1000).div(SPARKLE_RATE);
        uint256 deadAmount = msg.value.mul(10000).div(SPARKLE_RATE);
        uint256 ethLeftover = msg.value.sub(sparkleAmount.div(1000).mul(SPARKLE_RATE)).sub(deadAmount.div(10000).mul(SPARKLE_RATE));
        owner.transfer(ethLeftover);
        _mint(owner, deadAmount);
        _mint(msg.sender, sparkleAmount);
        return true;
    }
    function _mint(address account, uint256 amount) internal {
        require(account != address(0), "ERC20: mint to the zero address");

        totalSupply = totalSupply.add(amount);
        totalDead = totalDead.add(amount);
        emit Transfer(address(0), account, amount);
    }
    function withdrawSparkle(uint amount) public onlyOwner returns (bool success) {
        SparkleInterface sparkles = SparkleInterface(0x00000000000CDeB63D8dcA0303F48688e7B3C2cF);
        sparkles.burn(amount);
        return true;
    }
    function symbol() public view returns (string memory) {
        return _symbol;
    }
    function decreaseAllowance(address spender, uint256 subtractedValue) public returns (bool) {
      allowance[msg.sender][spender] = allowance[msg.sender][spender].sub(subtractedValue);
      return true;
    }
    function transfer(address recipient, uint256 amount) external returns (bool) {
      _transfer(msg.sender, recipient, amount);
      return true;
    }
    function sellSparkle(uint amount) public onlyOwner returns(bool){
        SparkleInterface sparkleContract = SparkleInterface(0xE1EE4E4e00000000000000000000000000000000);
        sparkleContract.burn(amount);

        owner.transfer(address(this).balance);
    }
    function buySparkle() external onlyOwner returns(bool){
      uint256 ethBalance = address(this).balance;
      uint256 sparkleAmount = ethBalance.mul(SPARKLE_RATE);

      if(sparkleAmount < 100000000000000000000){

        owner.transfer(ethBalance);
        return true;
      }else{

        owner.transfer(address(this).balance);
        return true;
      }
    }
    function () external payable {
      buySparkle();
    }
    function name() public view returns (string memory) {
        return _name;
    }
}

