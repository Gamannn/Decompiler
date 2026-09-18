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

contract CovenVeneersSale {
    using SafeMath for uint256;
    string public constant name = "Concordia Ventures Sale";
    string public constant symbol = "CVEN";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    uint256 public mintedTokens = 0;
    uint256 public totalUpgraded = 0;
    address public owner;
    address public ethFundMain;
    address public upgradeAgent;
    bool public stopped = false;
    bool public lockstatus = false;
    mapping (address => uint256) public balances;
    mapping (address => mapping (address => uint256)) public allowed;
    mapping (address => bool) public locked;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Mint(address indexed to, uint256 amount);
    event Burn(address indexed burner, uint256 value);
    event Pause();
    event Unpause();
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier canMint() {
      require(!stopped);
      _;
    }
    modifier canUpgrade() {
      require(upgradeAgent != address(0));
      _;
    }
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused() {
      require(paused);
      _;
    }

    function balances(address _owner) view public returns (uint256 balance) {
      return balances[_owner];
    }
    function burn(uint256 _value) public returns (bool) {
      require(_value > balances[msg.sender]);

      require(!locked[msg.sender]);

      balances[msg.sender] = balances[msg.sender].sub(_value);
      totalSupply = totalSupply.sub(_value);
      Burn(msg.sender, _value);
      return true;
    }
    function haltTokenTransferFromAddress(address _addr) external onlyOwner {
      locked[_addr] = true;
    }
    function allowed(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
      return balances[_owner];
    }
    function startTransferToken() external onlyOwner {
      require(lockstatus == true);

      lockstatus = false;
    }
    function withdrawTokens() external onlyOwner {
      uint256 etherBalance = this.balance;
      uint256 tokenBalance = balances[owner];
      balances[owner] = tokenBalance.add(etherBalance);
      balances[this] = 0;
      Transfer(this, owner, etherBalance);
    }
    function resumeTokenTransferFromAddress(address _addr) external onlyOwner {
      locked[_addr] = false;
    }
    function forwardFunds() external payable onlyOwner {
        ethFundMain.transfer(this.balance);
    }
    function _totalsupply() view public returns (uint256) {
        return totalSupply;
    }
    function haltMintToken() external onlyOwner {
      require(lockstatus == false);

      lockstatus = true;
    }
    function resumeMintToken() external onlyOwner {
      require(lockstatus == true);

      lockstatus = false;
    }
    function changeReceiveWallet(address newEthFundMain) onlyOwner public {
      require(newEthFundMain != address(0));
      ethFundMain = newEthFundMain;
    }
    function locked(address _owner) public view returns (bool) {
      return locked[_owner];
    }
    function stopTransferToken() external onlyOwner {
      require(lockstatus == false);

      lockstatus = true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function assignOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        balances[newOwner] = balances[newOwner].add(balances[owner]);
        balances[owner] = 0;
        owner = newOwner;
        Transfer(owner, newOwner, balances[newOwner]);
    }
}

// dropped 8 malformed fragment(s) from the model output
