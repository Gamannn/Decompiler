pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 _a, uint256 _b) internal pure returns (uint256 c) {

        if (_a == 0) {
            return 0;
        }

        c = _a * _b;
        assert(c / _a == _b);
        return c;
    }

    function div(uint256 _a, uint256 _b) internal pure returns (uint256) {

        return _a / _b;
    }

    function sub(uint256 _a, uint256 _b) internal pure returns (uint256) {
        assert(_b <= _a);
        return _a - _b;
    }

    function add(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        c = _a + _b;
        assert(c >= _a);
        return c;
    }
}

contract TokenERC20 {
    using SafeMath for uint256;
    address public owner;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    uint256 public totalSupply;
    uint256 public minInvestment;
    uint256 public loanSize;
    uint256 public withdrawalSize;
    uint256 public totalInvested;
    address public loaner;
    string public name;
    string public symbol;
    uint8 public decimals;
    bool private stopped;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier stopInEmergency {
        require(!stopped);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function approve(address _spender, uint256 _tokens) public returns (bool success) {
        return super.approve(_spender, _tokens);
    }
    function transferFrom(address _from, address _to, uint256 _tokens) public onlyPayloadSize(3 * 32) returns (bool success) {
        transferInternal(_from, _to, _tokens);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_tokens);
        emit Approval(_from, msg.sender, allowed[_from][msg.sender]);
        return true;
    }
    function transferInternal(address _from, address _to, uint256 _tokens) internal {
        require(_to != address(0), ERC20: transfer to the zero address);

        balances[_from] = balances[_from].sub(_tokens);
        balances[_to] = balances[_to].add(_tokens);
        emit Transfer(_from, _to, _tokens);
    }
    function returnDebt() public payable {
        withdrawalSize += msg.value;
        emit Transfer(msg.sender, this, msg.value);
    }
    function rate() public view returns (uint256) {
        return withdrawalSize;
    }
    function withdraw(uint256 _amount) public {
        require(withdrawalSize > 0, "SafeMath: division by zero");
        uint256 amount = _amount.div(loanSize);

        require(amount <= withdrawalSize, "ERC20: burn from the zero address");

        msg.sender.transfer(amount);

        withdrawalSize = withdrawalSize.sub(amount);
        balances[msg.sender] = balances[msg.sender].sub(_amount);
        totalSupply = totalSupply.sub(_amount);

        emit Transfer(msg.sender, address(0), _amount);
        emit ERC20Burned(msg.sender, _amount);
    }
    function loan(uint256 _amount) external {
        require(msg.sender == loaner);
        require(_amount > loanSize);

        loaner.transfer(_amount);

        loanSize = loanSize.sub(_amount);
        emit Transfer(loaner, this, _amount);
    }
    function increaseAllowance(address _spender, uint256 _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function renounceOwnership() external onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function isOwner() public view returns(bool) {
        return msg.sender == owner;
    }
    function decreaseAllowance(address _spender, uint256 _subtractedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].sub(_subtractedValue);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {
        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function getLoanSize() public view returns (uint256) {
        return loanSize;
    }
    function buyTokens() public payable {
        require(msg.value > minInvestment);

        uint256 tokens = msg.value.mul(loanSize).div(minInvestment);
        _transfer(0, msg.sender, tokens);

        totalInvested = totalInvested.add(msg.value);
        withdrawalSize = withdrawalSize.add(msg.value);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        emit OwnershipTransferred(owner, _newOwner);
        owner = _newOwner;
    }
    function setLoaner(address _loaner) external onlyOwner {
        loaner = _loaner;
    }
}

