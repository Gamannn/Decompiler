pragma solidity ^0.4.18;

contract PreSale {
    address owner;
    address newOwner;
    address preSaleContract;
    string public name = "CryptoPunks";
    string public symbol = "CPN";
    uint8 public decimals = 0;
    uint256 public _totalSupply = 0;
    uint256 public saleLimit = 0;
    uint256 public alreadySold = 0;
    uint256 public firstWavePrice = 0.001 ether;
    uint256 public secondWavePrice = 0.0005 ether;
    uint256 public thirdWavePrice = 0.00025 ether;
    bool public saleOngoing = false;
    mapping (address => uint8) approvedForSale;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function pushToApproved(address _address, uint8 _waveNumber) public onlyOwner returns(bool success) {
        approvedForSale[_address] = _waveNumber;
        return true;
    }
    function totalSupply() public constant returns (uint256 supply) {}
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        balances[_from] = sub(balances[_from], _value);
        allowed[_from][msg.sender] = sub(allowed[_from][msg.sender], _value);
        balances[_to] = add(balances[_to], _value);
        Transfer(_from, _to, _value);
        return true;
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
    function burnTokens(uint256 _amount) public returns(bool success) {
        balances[msg.sender] = sub(balances[msg.sender], _amount);
        _totalSupply = add(_totalSupply, _amount);

        Transfer(msg.sender, address(0), _amount);
        return true;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function owner() public constant returns (address o_owner) { o_owner = owner; }
    function setPrices(uint256 _firstWavePrice, uint256 _secondWavePrice, uint256 _thirdWavePrice) public onlyOwner returns(bool success) {
        firstWavePrice = _firstWavePrice;
        secondWavePrice = _secondWavePrice;
        thirdWavePrice = _thirdWavePrice;
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        balances[msg.sender] = sub(balances[msg.sender], _value);
        balances[_to] = add(balances[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function preSaleContract() public constant returns (address) {
        return preSaleContract;
    }
    function setPreSaleContract(address _preSaleContract) public onlyOwner returns(bool success) {
        preSaleContract = _preSaleContract;
        return true;
    }
    function updateSaleStatus() public onlyOwner returns(bool success) {
        saleOngoing = !saleOngoing;
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);

        if(!_spender.call(bytes4(bytes32(sha3("approveAndCall(address,uint256,bytes)"))), msg.sender, _value, _extraData)) { throw; }
        return true;
    }
    function newOwner() public constant returns (address) {
        return newOwner;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

// dropped 2 malformed fragment(s) from the model output
