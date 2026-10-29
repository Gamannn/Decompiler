pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract DigtalHuntToken {
    using SafeMath for uint256;
    string public constant name = "Digital Hunt Token";
    string public constant symbol = "DHT";
    uint8 public constant decimals = 18;
    uint256 _totalSupply = 1000000000000000000000000000;
    address public contract_owner_address;
    bool isSaleActive = false;
    uint256 public start_sale;
    uint256 public presalePeriod;
    address public affiliateAddress;
    uint256 public maxAmountPresale_USD = 100000000000000000000000000;
    uint256 public soldAmount_USD = 0;
    mapping(address => uint256) balances;
    mapping(address => mapping(address=>uint256)) allowed;
    mapping(address => uint256) public ETHBalance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner(){
        require(msg.sender==contract_owner_address);
        _;
    }

    function approve(address _spender, uint256 _value) public returns(bool){
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender,_spender,_value);
        return true;
    }
    function totalSupply() public view returns (uint256){
        return _totalSupply;
    }
    function transferSale(address _to, uint256 _value, uint256 _USDamount, uint256 _affiliateBonus) public returns(bool success){
        require(_to != address(0));
        require(_value > balances[msg.sender]);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        soldAmount_USD += _USDamount;
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns(bool){
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);

        emit Transfer(_from,_to,_value);
        return true;
    }
    function burn(uint256 _amount) public{
        require(_amount<=balances[msg.sender]);
        balances[msg.sender] = balances[msg.sender].sub(_amount);
        _totalSupply = _totalSupply.sub(_amount);
        emit Transfer(msg.sender, address(0), _amount);
    }
    function depositContrac(uint256 amount_in_wei) public payable returns(bool){
        ETHBalance[msg.sender] = ETHBalance[msg.sender].add(amount_in_wei);
        msg.sender.transfer(amount_in_wei);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256){
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns(bool){
        require(_to != address(0));
        require(_value <= balances[msg.sender]);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender,_to,_value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining){
        return allowed[_owner][_spender];
    }
    function refund(address _investor) public returns(bool){
        require(address(this).balance > 0);
        uint256 tokens = balances[_investor];
        uint256 eth = ETHBalance[_investor];
        require(now>start_sale+presalePeriod*1 days && soldAmount_USD<maxAmountPresale_USD);
        require(tokens>0);
        require(eth>0);

        balances[_investor] = balances[_investor].sub(tokens);
        ETHBalance[msg.sender] = ETHBalance[msg.sender].add(eth);
        ETHBalance[_investor] = 0;
        _investor.transfer(eth);
        return true;
    }
}

