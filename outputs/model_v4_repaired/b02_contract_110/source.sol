pragma solidity ^0.4.18;

contract tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData); }

contract Token {
    address public preSaleContract;
    address public newOwner;
    address public owner;
    string public name = "Squishy";
    string public symbol = "SQX";
    uint8 public decimals = 18;
    uint256 public _totalSupply = 0;
    uint256 public saleLimit = 0;
    uint256 public alreadySold = 0;
    uint256 public firstWavePrice = 0;
    uint256 public secondWavePrice = 0;
    uint256 public thirdWavePrice = 0;
    bool public saleOngoing = false;
    mapping (address => uint8) approvedTokens;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }
    modifier onlyPreSaleContract {
        require(msg.sender == preSaleContract);
        _;
    }
    modifier onlyValidTokenAmount(uint256 amount) {
        require(amount <= 1000000000000000000 * 10000);
        require(_totalSupply + amount <= 1000000000000000000 * 10000);
        require(alreadySold + amount <= 1000000000000000000 * 10000);
        _;
    }
    modifier onlyValidAddress(address addr) {
        require(addr != address(0));
        _;
    }
    modifier onlyValidPrice(uint256 price) {
        require(price > 0);
        _;
    }
    modifier onlyValidSaleStatus(bool status) {
        require(status == true || status == false);
        _;
    }
    modifier onlyValidDecimals(uint8 dec) {
        require(dec >= 0 && dec <= 18);
        _;
    }
    modifier onlyValidBalance(uint256 bal) {
        require(bal >= 0);
        _;
    }
    modifier onlyValidAllowance(uint256 allow) {
        require(allow >= 0);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function pushToApproved(address _addr, uint8 tokenType) external onlyOwner returns (bool success) {
        approvedTokens[_addr] = tokenType;
        return true;
    }
    function totalSupply() constant public returns (uint256 tsupply) {
        tsupply = _totalSupply - balances[address(0)];
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        balances[_from] = sub(balances[_from], _value);
        allowed[_from][msg.sender] = sub(allowed[_from][msg.sender], _value);
        balances[_to] = add(balances[_to], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        return a - b;
    }
    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);
        return c;
    }
    function burnTokens(uint256 amount) returns (bool success) {
        balances[msg.sender] = sub(balanceOf(msg.sender), amount);
        balances[address(0)] = add(balances[address(0)], amount);
        Transfer(msg.sender, address(0), amount);
        return true;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function setPrices(
        uint256 newFirstWavePrice,
        uint256 newSecondWavePrice,
        uint256 newThirdWavePrice
    )
    onlyOwner
    public
    returns (bool success) {
        firstWavePrice = newFirstWavePrice;
        secondWavePrice = newSecondWavePrice;
        thirdWavePrice = newThirdWavePrice;
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        balances[msg.sender] = sub(balanceOf(msg.sender), _value);
        balances[_to] = add(balances[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setPreSaleContract(address _preSaleContract) external onlyOwner returns (bool success) {
        preSaleContract = _preSaleContract;
        return true;
    }
    function updateSaleStatus() external onlyOwner returns (bool success) {
        saleOngoing = !saleOngoing;
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
        public
        returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);

        if(!_spender.call(bytes4(bytes32(sha3("receiveApproval(address,uint256,address,bytes)"))), msg.sender, _value, this, _extraData)) { throw; }
        return true;
    }
    function allowance(address _owner, address _spender) view public returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

// dropped 2 malformed fragment(s) from the model output
