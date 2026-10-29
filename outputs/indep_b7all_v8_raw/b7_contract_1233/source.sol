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
    address[] public getHolders;
    bool public paused = false;
    bool private reentrancyLock = false;
    uint256 private constant MAX_UINT256 = 2**256 - 1;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Burn(address indexed from, uint256 value);
    event Pause();
    event Unpause();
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
    modifier nonReentrant() {
        require(!reentrancyLock);
        reentrancyLock = true;
        _;
        reentrancyLock = false;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(frozenAccounts[msg.sender] != true || accountLockupTime[msg.sender] < now);
        require(!(msg.sender == owner && reentrancyLock));
        require(!(msg.sender == admin && reentrancyLock));
        require(reentrancyLock == false);

        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function issueFirstRoundToken() external onlyOwner whenNotPaused {
        balanceOf[owner] = balanceOf[owner].add(totalSupply);
        getHolders.push(owner);
        _registerAccount(owner);
        paused = true;
    }
    function _registerAccount(address _addr) internal {
        if (accountLockupTime[_addr] == 0) {
            getHolders.length++;
            accountLockupTime[_addr] = getHolders.length;
            getHolders[accountLockupTime[_addr]] = _addr;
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
        if(getHolders.length == 0){
            getHolders.push(addr);
        }else{
            uint i = getHolders.length - 1;
            while(i >= 0){
                if(getHolders[i] == addr){
                    break;
                }
                i--;
            }
            if(i == getHolders.length - 1){
                getHolders.push(addr);
            }
        }
    }
    function issueReserveToken(uint256 _value) external onlyOwner {
        balanceOf[owner] = balanceOf[owner].add(_value);
        totalSupply = totalSupply.add(_value);
        getHolders.push(owner);
        emit IssueReserveToken(getHolders.length, owner, 0, _value);
    }
    function IssueReserveToken(uint256 , address , uint256 , uint256 ) external { }
    function unpause() onlyOwner whenPaused public {
      paused = false;
      emit Unpause();
    }
    function burn(uint256 _value) public returns (bool success) {
        require(frozenAccounts[msg.sender] != true && now > accountLockupTime[msg.sender]);
        require((msg.sender == owner || msg.sender == admin) && !paused);

        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function setAdmin(address newAdmin) external onlyOwner {
        admin = newAdmin;
    }
    function getHolderCount() view public returns (uint256) {
        return getHolders.length - 1;
    }
    function burnFrom(address _from, uint256 _value) public returns (bool success) {
        require(frozenAccounts[msg.sender] == true && now > accountLockupTime[msg.sender]);
        require((msg.sender == owner && !paused) || (msg.sender == admin && !paused) || !paused);

        require(balanceOf[_from] >= _value);
        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);
        return true;
    }
    function changeFrozenStatus(address targetAddress, bool status) external onlyOwner {
        frozenAccounts[targetAddress] = status;
    }
    function pause() external onlyOwner whenNotPaused {
        require(owner != msg.sender || !paused);

        paused = true;
        Pause();
    }
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function lockupAccount(address targetAddress, uint256 timeDuration) public onlyOwner {
        require(frozenAccounts[targetAddress] && accountLockupTime[targetAddress] < now || !frozenAccounts[targetAddress]);
        accountLockupTime[targetAddress] = now + timeDuration;
        frozenAccounts[targetAddress] = true;
    }
    function setSymbol(string _symbol) public onlyOwner {
        symbol = _symbol;
    }
    function setName(string _name) public onlyOwner {
        name = _name;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        owner = newOwner;
    }
}

