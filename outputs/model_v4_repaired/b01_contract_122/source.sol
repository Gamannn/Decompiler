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

contract CVEN {
    using SafeMath for uint256;
    string public constant name = "Concordia Ventures Stablecoin";
    string public constant symbol = "CVEN";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 1000000000000000000000000000;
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
    event Minting(address indexed target, uint256 value);
    event Burnt(address indexed burner, uint256 value);
    event Upgraded(address indexed from, address indexed to, uint256 value);
    modifier canPay {
        require(msg.value > 0);
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyUpgradeAgent {
        require(msg.sender == upgradeAgent);
        _;
    }
    modifier onlyHaltable {
        require(!stopped);
        _;
    }
    modifier onlyNotLocked(address _owner) {
        require(locked[_owner] == false);
        _;
    }
    modifier onlyLockable(address _owner) {
        require(locked[_owner] == true);
        _;
    }

    function burn(uint256 _value) public returns (bool success) {
        require(_value <= balances[msg.sender]);

        require(lockstatus == false);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burnt(msg.sender, _value);
        return true;
    }
    function haltTokenTransferFromAddress(address _owner) external onlyOwner {
        locked[_owner] = true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function startTransferToken () onlyOwner onlyNotLocked public {
    	lockstatus = false;
    }
    function mintedTokens() public view returns (uint256) {
    	return totalSupply;
    }
    function withdrawTokens() external onlyOwner {
        uint256 amount = balances[this];
        balances[owner] = balances[this].add(amount);
        balances[this] = 0;
        Transfer(this, owner, amount);
    }
    function resumeTokenTransferFromAddress(address _owner) external onlyOwner {
        delete locked[_owner];
    }
    function forwardFunds() external payable onlyOwner {
        ethFundMain.transfer(this.balance);
    }
    function _totalsupply() public view returns (uint256 total_Supply) {
        total_Supply = totalSupply;
    }
    function haltMintToken() external onlyOwner {
        require(stopped == false);
        stopped = true;
    }
    function resumeMintToken () onlyOwner whenStopped public {
        stopped = false;
    }
    function changeReceiveWallet(address newWallet) onlyOwner public {
        require(newWallet != address(0));
        require(newWallet != address(this));

        ethFundMain = newWallet;
    }
    function totalUpgraded() public view returns (uint256) {
        return totalUpgraded;
    }
    function stopTransferToken () public onlyOwner onlyNotLocked {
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

// dropped 7 malformed fragment(s) from the model output
