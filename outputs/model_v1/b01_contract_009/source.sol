pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Token {
    using SafeMath for uint256;
    address constant public contractId = 0x55B86BC24F77738576716A36431588AE768D80D0;
    mapping(address => uint256) balances;
    uint256 totalSupply_;
    mapping(address => mapping(address => uint256)) allowed;
    AccessPolicy public accessPolicy;
    string public constant name = "Token";
    string public constant symbol = "TKN";
    uint8 public constant decimals = 18;
    string public constant version = "1.0";
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(accessPolicy.owner() == msg.sender);
        _;
    }
    modifier onlyMinter() {
        require(accessPolicy.minter() == msg.sender);
        _;
    }
    modifier onlyBurner() {
        require(accessPolicy.burner() == msg.sender);
        _;
    }
    modifier onlyPauser() {
        require(accessPolicy.pauser() == msg.sender);
        _;
    }
    modifier onlyOperator() {
        require(accessPolicy.operator() == msg.sender);
        _;
    }
    modifier onlyAuthorized() {
        require(accessPolicy.authorized(msg.sender));
        _;
    }
    modifier onlyNotPaused() {
        require(!accessPolicy.paused());
        _;
    }
    modifier onlyPaused() {
        require(accessPolicy.paused());
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        require(_value == 0 || allowed[msg.sender][_spender] == 0);

        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        _transfer(_from, _to, _value);
        return true;
    }
    function withdraw(uint256 amount) external {
        require(balances[msg.sender] >= amount);
        balances[msg.sender] = balances[msg.sender].sub(amount);
        totalSupply_ = totalSupply_.sub(amount);
        emit Transfer(msg.sender, address(0), amount);
        msg.sender.transfer(amount);
    }
    function setAccessPolicy(AccessPolicy newAccessPolicy, address minter) public onlyOwner {
        require(newAccessPolicy.initialize(minter, this));
        accessPolicy = newAccessPolicy;
        emit OwnershipTransferred(owner(), address(newAccessPolicy));
    }
    function withdrawAndSend(address _to, uint256 _value) external payable {
        if (_value < msg.value) revert("NF_ET_NO_DEPOSIT");
        if (_value > msg.value) _withdraw(_value.sub(msg.value));

        emit Transfer(msg.sender, _to, _value);

        _to.transfer(_value);
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function depositAndTransfer(address _to, uint256 _value, bytes _data) public payable returns (bool success) {
        deposit();
        return transfer(_to, _value, _data);
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(super.transferFrom(msg.sender, _to, _value));
        return true;
    }
    function transfer(address _to, uint256 _value, bytes _data) public returns (bool success) {
        return super.transfer(_to, _value).and(super.transferAndCall(_to, _value, _data));
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) public returns (bool success) {
        require(approve(_spender, _value));

        ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _value, this, _extraData);
        return true;
    }
    function deposit() payable public {
        balances[msg.sender] = balances[msg.sender].add(msg.value);
        totalSupply_ = totalSupply_.add(msg.value);
        emit Transfer(0x0, msg.sender, msg.value);
    }
    function allowance(address owner, address spender) public view returns (uint256) {
        return allowed[owner][spender];
    }
}
