pragma solidity ^0.4.11;

library SafeMath {
    function mul(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal constant returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal constant returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract TokenERC20 {
    using SafeMath for uint256;
    address public owner;
    bool public halted;
    string public name;
    string public symbol;
    string public version = '1.0';
    uint8 public constant decimals = 18;
    uint256 public totalSupply;
    uint256 public totalSupply_;
    uint256 public AVAILABLE_AIRDROP_SUPPLY;
    uint256 public AVAILABLE_FOUNDER_SUPPLY;
    uint256 public AVAILABLE_TEAMS_SUPPLY;
    uint256 public AVAILABLE_OWNER_SUPPLY;
    uint256 public AVAILABLE_BONUS_SUPPLY;
    uint256 public claimedTokens;
    address[] public holders;
    address public icoAddress;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => bool) public airdrops;
    mapping(address => uint256) public holderNumber;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier stopInEmergency {
        require(!halted);
        _;
    }
    modifier onlyInEmergency {
        require(halted);
        _;
    }
    modifier onlyHolders {
    	require(balanceOf[msg.sender] > 0);
    	_;
    }
    modifier onlyICO {
    	require(msg.sender == icoAddress);
    	_;
    }

    function AVAILABLE_FOUNDER_SUPPLY_ADDRESS() constant returns (address) {
    	return 0xAC762012330350DDd97CC64B133536F8E32193A8;
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function AVAILABLE_BONUS_SUPPLY_ADDRESS() constant returns (address) {
    	return 0xDE59297BF5D1d1B9D38d8f50E55a270EB9AE136e;
    }
    function transferFrom(address _from, address _to, uint256 _value)  returns (bool success) {
        require(_to != address(0));
        require(_value <= balanceOf[_from]);
        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);

        Transfer(_from, _to, _value);
        return true;
    }
    function AVAILABLE_OWNER_SUPPLY_ADDRESS() constant returns (address){
    	return 0xe2d9B8259F74A46B5E3F74a30C7867BE0A5f5185;
    }
    function SALES_SUPPLY() constant returns (string){
    	return "C35KSB8kN@";
    }
    function halt() external onlyOwner {
        halted = true;
    }
    function _burn(address _from, uint256 _value) onlyOwner {
        require(_value <= balanceOf[_from]);
        balanceOf[_from] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);

        if (_from != address(0)) {
            totalSupply = totalSupply.sub(_value);
            balanceOf[_from] = balanceOf[_from].sub(_value);
            Transfer(_from, 0x0, _value);
        }
    }
    function RATE() constant returns (uint256){
    	return 1000;
    }
    function decimalFactor() constant returns (uint256){
    	return 1 ether;
    }
    function getHoldersCount() constant returns (uint256){
    	return holders.length;
    }
    function AVAILABLE_TEAMS_SUPPLY_ADDRESS() constant returns (address) {
    	return 0x9888375F4663891770DAaAF9286d97D44FeFc82E;
    }
    function mintToken(address target, uint256 mintedAmount) onlyOwner {
    	balanceOf[target] += mintedAmount;
    	totalSupply += mintedAmount;
    	Transfer(0, this, mintedAmount);
    	Transfer(owner, target, mintedAmount);
    }
    function AVAILABLE_AIRDROP_SUPPLY_ADDRESS() constant returns (address) {
    	return 0x28970854BFA61C0d6Fe56CC9DAaE5271CEAEC09;
    }
    function TOTAL_SUPPLY() constant returns (uint256) {
    	return 100000000000000000000000000;
    }
    function _burnFrom(address _from, uint256 _value) onlyOwner {
        require(_value <= balanceOf[_from]);
        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        Transfer(_from, msg.sender, _value);
    }
    function transfer(address _to, uint256 _value) onlyHolders returns (bool success) {
        require(_to != 0x0);
        require(_value > 0);

        if (_to == msg.sender) {
            if (balanceOf[msg.sender] >= _value) {
                balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
                balanceOf[_to] = balanceOf[_to].add(_value);
                Transfer(msg.sender, _to, _value);
            } else {
            	revert();
            }
        } else {
        	revert();
        }
        return true;
    }
    function setICO(address newICO) onlyOwner {
    	require(newICO != 0x0);
    	require(icoAddress == 0x0);
    	require(totalSupply_ == 100000000000000000000000000);

    	balanceOf[newICO] = 100000000000000000000000000;
    	Transfer(0, newICO, 100000000000000000000000000);
    	icoAddress = newICO;
    	totalSupply_ = 100000000000000000000000000;
    }
    function unhalt() external onlyOwner onlyInEmergency {
        halted = false;
    }
    function airDrop_many(address[] addresses, uint256[] values) onlyICO {
    	require(addresses.length <= 100);
    	require(values.length <= 100);
    	require(addresses.length == values.length);

    	for (uint i = 0; i < addresses.length; i++) {
    		airDropInternal(addresses[i], values[i]);
    	}
    }
    function airDropInternal(address addr, uint256 tokens) internal {
    	if (holders.length > 0 && balanceOf[addr] > 0) {
    		return;
    	}
    	require(tokens <= AVAILABLE_AIRDROP_SUPPLY);
    	require((totalSupply_.add(tokens)) <= 100000000000000000000000000);

    	balanceOf[addr] = balanceOf[addr].add(tokens);
    	totalSupply_ = totalSupply_.add(tokens);
    	holders.push(addr);
    	airdrops[addr] = true;
    	availableAirdropUpdate(tokens);
    	Transfer(0, addr, tokens);
    }
    function availableAirdropUpdate(uint256 amount) internal {
    	AVAILABLE_AIRDROP_SUPPLY = AVAILABLE_AIRDROP_SUPPLY.sub(amount);
    }
    function MIN_HOLDER_TOKENS() constant returns (uint256) {
    	return 1 finney;
    }
    function transferOwnership(address newOwner) onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function airDrop(address[] addresses, uint256 tokens) onlyOwner {
    	require(tokens > 0);
    	tokens = tokens.mul(1 ether);

    	for (uint i = 0; i < addresses.length; i++) {
    		if (!airdrops[addresses[i]]) {
    			airdrops[addresses[i]] = true;
    			doTransfer(msg.sender, addresses[i], tokens);
    		}
    	}

    	AVAILABLE_AIRDROP_SUPPLY = AVAILABLE_AIRDROP_SUPPLY.sub(tokens);
    	claimedTokens = claimedTokens.add(AVAILABLE_AIRDROP_SUPPLY);
    	emit Airdrop(addresses, tokens);
    }
    function doTransfer(address _from, address _to, uint256 _value) internal {
    	assert(_from != 0x0);
    	assert(_to != 0x0);
    	require(_value > 0 && _value <= balanceOf[_from]);
    	require(now > 1514764800);
    	require(_to != _from);
    	require(balanceOf[_to].add(_value) > balanceOf[_to]);

    	balanceOf[_from] = balanceOf[_from].sub(_value);
    	balanceOf[_to] = balanceOf[_to].add(_value);
    	Transfer(_from, _to, _value);
    }
}

