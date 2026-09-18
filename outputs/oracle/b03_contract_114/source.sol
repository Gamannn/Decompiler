pragma solidity ^0.5.0;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract dETH {
    using SafeMath for uint256;
    string private _name;
    string private _symbol;
    uint8 private _decimals;
    mapping (address => uint256) private _balances;
    mapping (address => mapping (address => uint256)) private _allowances;
    uint256 private _totalSupply;
    uint256 private _totalDead;
    uint256 private _numberOfBuys;
    address payable charon = 0x4C3cC1D2229CBD17D26ec984F2E1b9bD336cBf69;
    address payable deployed_sparkle = 0x286ae10228C274a9396a05A56B9E3B8f42D1cE14;
    uint256 constant private COST_PER_SPARKLE = 1e14;
    uint256 constant private MAX_SPARKLE_SUPPLY = 400000000 * 10 ** 18;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function approve(address spender, uint256 value) public returns (bool) {
        _approve(msg.sender, spender, value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function transferFrom(address sender, address recipient, uint256 amount) public returns (bool) {
        _transfer(sender, recipient, amount);
        _approve(sender, msg.sender, _allowances[sender][msg.sender].sub(amount));
        return true;
    }
    function decimals() public view returns (uint8) {
        return _decimals;
    }
    function increaseAllowance(address spender, uint256 addedValue) public returns (bool) {
        _approve(msg.sender, spender, _allowances[msg.sender][spender].add(addedValue));
        return true;
    }
    function mintDeth() public payable returns (bool) {

        require(msg.value > 1e16, "Insufficient deposit. Minimum mint is .01 eth");

        if (msg.value >= 3000000000000000000) {
          uint256 amount = msg.value.sub(1e16);
          uint256 amountBonus = amount.mul(13).div(10);
          uint256 _price = _numberOfBuys.add(1000);
          uint256 buyerAmount = amountBonus.div(_price).mul(1000);
          _numberOfBuys = _numberOfBuys.add(1);

          address payable riverStyx = address(createDeath());

          riverStyx.call.value(buyerAmount).gas(25000)("");

          _balances[msg.sender] = _balances[msg.sender].add(buyerAmount);

          _totalSupply = _totalSupply.add(buyerAmount);
          _totalDead = _totalDead.add(amount);

          emit Transfer(address(0), msg.sender, buyerAmount);

          return true;
        } else {
        uint256 amount = msg.value.sub(1e16);
        uint256 _price = _numberOfBuys.add(1000);
        uint256 buyerAmount = amount.div(_price).mul(1000);
        _numberOfBuys = _numberOfBuys.add(1);

        address payable riverStyx = address(createDeath());

        riverStyx.call.value(buyerAmount).gas(25000)("");

        _balances[msg.sender] = _balances[msg.sender].add(buyerAmount);

        _totalSupply = _totalSupply.add(buyerAmount);
        _totalDead = _totalDead.add(amount);

        emit Transfer(address(0), msg.sender, buyerAmount);

        return true;
        }
    }
    function balanceOf(address account) public view returns (uint256) {
        return _balances[account];
    }
    function withdrawSparkle(uint256 amount) public returns (bool) {
    require(msg.sender == charon, "Access denied.");
        Sparkle(deployed_sparkle).transfer(charon, amount);
        return true;
              }
    function symbol() public view returns (string memory) {
        return _symbol;
    }
    function decreaseAllowance(address spender, uint256 subtractedValue) public returns (bool) {
        _approve(msg.sender, spender, _allowances[msg.sender][spender].sub(subtractedValue));
        return true;
    }
    function transfer(address recipient, uint256 amount) public returns (bool) {
        _transfer(msg.sender, recipient, amount);
        return true;
    }
    function allowance(address owner, address spender) public view returns (uint256) {
        return _allowances[owner][spender];
    }
    function sellSparkle(uint256 amount) public returns (bool) {
        require(msg.sender == charon, "Access denied.");
        Sparkle(deployed_sparkle).sellSparkle(amount);
        charon.transfer(address(this).balance);
        return true;
    }
    function totalDead() public view returns (uint256) {
        return _totalDead;
    }
    function buySparkle() public returns (bool) {
      require(msg.sender == charon, "Access denied.");
      uint256 pot = address(this).balance;
      uint256 buyingAmount = pot.div(COST_PER_SPARKLE);
      uint256 sparkleSupply = Sparkle(deployed_sparkle).totalSupply();

      if (MAX_SPARKLE_SUPPLY >= sparkleSupply.add(buyingAmount)) {
      deployed_sparkle.call.value(pot).gas(120000)("");
      return true;
    } else {
      charon.transfer(address(this).balance);
      return true;
    }
    }
    function () external payable {
        mintDeth();
    }
    function name() public view returns (string memory) {
        return _name;
    }
}
