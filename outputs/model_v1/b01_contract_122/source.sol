pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract CovenVenturesSale {
    using SafeMath for uint256;
    string public constant name = "Cone Ventures Sale";
    string public constant symbol = "CVE";
    uint256 public constant decimals = 18;
    uint256 public totalSupply = 0;
    uint256 public mintedTokens = 0;
    uint256 public totalUpgraded = 0;
    address public owner;
    address public ethFundMain;
    address public upgradeAgent;
    bool public stopped = false;
    bool public lockstatus = true;
    mapping(address => uint256) public balances;
    mapping(address => mapping(address => uint256)) public allowed;
    mapping(address => bool) public locked;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Mint(address target, uint256 mintedAmount);
    event Burn(address burner, uint256 burnedAmount);
    event Upgrade(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyUpgradeAgent() {
      require(msg.sender == upgradeAgent);
      _;
    }
    modifier onlyNotStoppedIn {
      require(!stopped);
      _;
    }
    modifier onlyStoppedIn {
      require(stopped);
      _;
    }
    modifier onlyUnlocked(address account) {
      require(!locked[account]);
      _;
    }
    modifier onlyLocked(address account) {
      require(locked[account]);
      _;
    }

    function () payable external onlyUnlocked(msg.sender) onlyNotStoppedIn {
      require(msg.value > 0);
      mint(msg.sender, msg.value.mul(10**decimals));
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
      require(lockstatus == false);

      require(_spender != address(0));

      require(_value <= allowed[msg.sender][_spender]);

      require(!locked[msg.sender]);

      allowed[msg.sender][_spender] = _value;
      emit Approval(msg.sender, _spender, _value);
      return true;
    }
    function burn(uint256 _value) public returns (bool success) {

      require(_value <= balances[msg.sender]);

      require(!locked[msg.sender]);

      balances[msg.sender] = balances[msg.sender].sub(_value);
      totalSupply = totalSupply.sub(_value);

      Burn(msg.sender, _value);
      return true;
    }
    function haltTokenTransferFromAddress(address account) external onlyOwner {
      locked[account] = true;
    }
    function balanceOf(address tokenOwner) public view returns (uint256 balance) {
      return balances[tokenOwner];
    }
    function startTransferToken() onlyOwner onlyLocked public {
      lockstatus = false;
    }
    function withdrawTokens() onlyOwner public {
      uint256 amount = this.balance.add(balances[owner]);
      balances[owner] = amount;
      balances[this] = 0;
      Transfer(this, owner, amount);
    }
    function resumeTokenTransferFromAddress(address account) external onlyOwner {
      locked[account] = false;
    }
    function forwardFunds() onlyOwner public {
      ethFundMain.transfer(this.balance);
    }
    function _totalsupply() view public returns (uint256) {
      return totalSupply;
    }
    function haltMintToken() external onlyOwner onlyUnlocked(mintedTokens) {
      lockstatus = true;
    }
    function resumeMintToken() onlyOwner public {
      require(lockstatus);
      lockstatus = false;
    }
    function changeReceiveWallet(address newEthFundMain) onlyOwner public {
      require(newEthFundMain != address(0));
      ethFundMain = newEthFundMain;
    }
    function stopTransferToken() external onlyOwner onlyUnlocked(address(this)) {
      stopped = true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function assignOwnership(address newOwner) onlyOwner public {
      require(newOwner != address(0));
      balances[newOwner] = balances[owner].add(balances[owner]);
      balances[owner] = 0;
      owner = newOwner;
      emit Transfer(owner, newOwner, balances[newOwner]);
    }
}

// dropped 6 malformed fragment(s) from the model output
