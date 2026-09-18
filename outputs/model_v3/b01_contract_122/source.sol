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
    string public constant name = "Concordia Ventures";
    string public constant symbol = "CVEN";
    uint256 public constant decimals = 18;
    uint256 public totalSupply = 1000000000 * (10 ** decimals);
    uint256 public mintedTokens;
    uint256 public totalUpgraded;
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
    modifier canPay() {
        require(msg.value > 0);
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier whenNotStopped() {
        require(!stopped);
        _;
    }
    modifier whenStopped() {
        require(stopped);
        _;
    }
    modifier onlyUpgradeAgentCaller() {
        require(msg.sender == upgradeAgent);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }
    modifier onlyWhitelist() {
        require(locked[msg.sender] != true);
        _;
    }

    function balances(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function burn(uint256 _value) public returns (bool success) {
        require(_value > balances[msg.sender]);
        require(locked[msg.sender] != true);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(msg.sender, _value);
        return true;
    }
    function haltTokenTransferFromAddress(address _owner) external onlyOwner {
        locked[_owner] = true;
    }
    function allowed(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function startTransferToken () public onlyOwner {
        require(lockstatus == false);
        lockstatus = false;
    }
    function withdrawTokens() external {
        require(msg.sender == owner);
        uint256 tokens = balances[this];
        balances[owner] = balances[this].add(tokens);
        balances[this] = 0;
        Transfer(this, owner, tokens);
    }
    function resumeTokenTransferFromAddress(address _addr) external onlyOwner {
        delete locked[_addr];
    }
    function forwardFunds () public payable onlyOwner {
        ethFundMain.transfer(this.balance);
    }
    function _totalsupply() public view returns (uint256) {
        return totalSupply;
    }
    function haltMintToken() external onlyOwner {
        require(!lockstatus);

        lockstatus = true;
    }
    function resumeMintToken () public onlyOwner {
        require(lockstatus == false);

        lockstatus = false;
    }
    function changeReceiveWallet(address newEthFundMain) public onlyOwner {
        require(newEthFundMain != address(0));
        ethFundMain = newEthFundMain;
    }
    function locked(address _owner) public view returns (bool) {
        return locked[_owner];
    }
    function stopTransferToken () public onlyOwner {
        require(lockstatus == false);

        lockstatus = true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function assignOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        balances[newOwner] = balances[owner].add(balances[owner]);
        balances[owner] = 0;
        owner = newOwner;
        Transfer(owner, newOwner, balances[newOwner]);
    }
}

// dropped 12 malformed fragment(s) from the model output
