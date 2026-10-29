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

contract Token {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public balanceOf;
    address public owner;
    address public admin;
    mapping(address => bool) public frozenAccounts;
    mapping(address => uint256) public accountLockupTime;
    mapping(address => bool) public frozenAccounts;
    address[] public getHolders;
    bool public paused = false;
    bool private stopped = false;
    uint256 private constant firstRoundTotalSupply = 100000000000000000000000000;
    uint256 private constant reserveTotalSupply = 100000000000000000000000000;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Burn(address indexed burner, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAdmin() {
        require(msg.sender == admin);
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
    modifier stopInEmergency {
        require (!stopped);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(frozenAccounts[msg.sender] != true && now > accountLockupTime[msg.sender]);
        require((msg.sender != owner || stopped) && (msg.sender != admin || stopped) && !paused);

        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function issueFirstRoundToken () public onlyOwner stopInEmergency{
        balanceOf[owner] = balanceOf[owner].add(firstRoundTotalSupply);
        getHolders.push(owner);
        Transfer(0, owner, firstRoundTotalSupply);
        updateHolderList(owner);
        paused = true;
    }
    function updateHolderList(address holder) internal {
        if(accountLockupTime[holder] == 0){
            getHolders.push(holder);
            accountLockupTime[holder] = getHolders.length;
        }else{
            getHolders[accountLockupTime[holder]] = holder;
        }
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(frozenAccounts[msg.sender] != true && now > accountLockupTime[msg.sender]);
        require((msg.sender == owner || msg.sender == admin) && !paused);

        require(_value <= allowance[_from][msg.sender]);

        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(_to != 0x0);

        require(balanceOf[_from] >= _value);

        require(balanceOf[_to] + _value > balanceOf[_to]);

        uint previousBalances = balanceOf[_from] + balanceOf[_to];

        balanceOf[_from] -= _value;

        balanceOf[_to] += _value;
        addAddressToGetHolders(_to);

        emit Transfer(_from, _to, _value);

        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
    }
    function addAddressToGetHolders(address addr) internal {
        if(getHolders[addr] == 0){
            getHolders.push(addr);
        }
    }
    function issueReserveToken(uint256 tokens) external onlyOwner{
        balanceOf[owner] = balanceOf[owner].add(tokens);
        totalSupply = totalSupply.add(tokens);
        getHolders.push(owner);
        emit IssueReserveToken(getHolders.length, owner, 0, tokens);
    }
    function IssueReserveToken(uint256 , address , uint256 , uint256 ) external {}
    function unpause() onlyOwner whenPaused public {
        paused = false;
        Unpause();
    }
    function burn(uint256 _value) public returns (bool success) {
        require(frozenAccounts[msg.sender] != true && now > accountLockupTime[msg.sender]);
        require(owner != msg.sender || !paused);
        require(admin != msg.sender || !paused);
        require(balanceOf[msg.sender] >= _value);

        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function setAdmin(address newAdmin) external onlyOwner {
        admin = newAdmin;
    }
    function getHolderCount() public view returns (uint256) {
        return getHolders.length;
    }
    function burnFrom(address _from, uint256 _value) public returns (bool success) {
        require(frozenAccounts[msg.sender] == true && now > accountLockupTime[msg.sender]);
        require((msg.sender == owner || msg.sender == admin) && !paused);

        require(balanceOf[_from] >= _value);
        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);
        return true;
    }
    function changeFrozenStatus(address targetAddress, bool status) public onlyOwnerOrAdmin {
        frozenAccounts[targetAddress] = status;
    }
    function onlyOwnerOrAdmin() view internal {
        require((msg.sender == owner) || (msg.sender == admin));
    }
    function pause() onlyOwner whenNotPaused public {
        paused = true;
        Pause();
    }
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function lockupAccount(address targetAddress, uint256 time) public onlyOwner {
        require(frozenAccounts[targetAddress] == false || accountLockupTime[targetAddress] < now || frozenAccounts[targetAddress] == true);

        accountLockupTime[targetAddress] = now + time;
        frozenAccounts[targetAddress] = true;
    }
    function setSymbol(string _symbol) external onlyOwner{
        symbol = _symbol;
    }
    function setName(string newName) external onlyOwner{
        name = newName;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        owner = newOwner;
    }
}

