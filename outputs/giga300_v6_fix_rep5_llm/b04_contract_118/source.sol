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

contract Bitron_coin {
    using SafeMath for uint256;
    string public constant name = "Bitron coin";
    string public constant symbol = "BTO";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    address public owner;
    uint256 public _price_tokn = 100000000000000000;
    bool private stopped = false;
    address private admin = msg.sender;
    uint256 public postico_startdate;
    uint256 private _start_date;
    uint256 private _end_date;
    uint256 private _bonus_end_date;
    uint256 private _bonus_rate;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) allowed;
    uint256 public bonus;
    Stage public stage;
    enum Stage { ICO , POSTICO , PAUSED , ENDED }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier stopInEmergency {
        require(!stopped);
        _;
    }
    modifier onlyInEmergency {
        require(stopped);
        _;
    }
    modifier onlyAdmin {
        require(msg.sender == admin);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function () payable public{
        require(stage == Stage.ENDED);
        require((!stopped) && (msg.sender != owner));
        _price_tokn = (_price_tokn.mul(100).div(decimals));
        uint256 tokens = msg.value.div(_price_tokn);
        address investor = msg.sender;
        uint256 token_amount = tokens;
        require(token_amount > 0);
        require(balanceOf[this] >= token_amount);
        balanceOf[this] = balanceOf[this].sub(token_amount);
        balanceOf[investor] = balanceOf[investor].add(token_amount);
        Transfer(this, investor, token_amount);

    }
    function end_ICO () public onlyOwner
    {
        stage = Stage.ENDED;
        uint256 tokens_sold = balanceOf[this];
        uint256 tokens_remaining = balanceOf[owner];
        balanceOf[owner] = balanceOf[owner].add(tokens_sold);
        balanceOf[this] = 0;
        Transfer(this, owner, tokens_sold);

    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(_spender != 0x0);
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function setpricefactor( uint256 new_price ) public onlyOwner{
        _price_tokn = new_price;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(balanceOf[_from] >= _value && allowed[_from][msg.sender] >= _value && _value > 0);

        balanceOf[_from] = balanceOf[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function drain () external onlyOwner {
        address myAddress = this;
        uint256 etherBalance = myAddress.balance;
        admin.transfer(etherBalance);
    }
    function _totalsupply() public view returns (uint256){
        return totalSupply;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != 0x0);
        require(balanceOf[msg.sender] >= _value && _value >= 0);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function ResumeICO () public onlyOwner
    {
        stopped = false;
    }
    function PauseICO () public onlyOwner
    {
        stopped = true;
    }
    function start_POSTICO () public onlyOwner
    {
        require(stage == Stage.ICO );
        stage = Stage.POSTICO ;
        admin = 0x0;
        _bonus_rate = 1000000000000000000;
        balanceOf[address(this)] = _bonus_rate;
        postico_startdate = now;
        _end_date = now + 1 weeks;
        _price_tokn = 5;
        Transfer(0x0, this, _bonus_rate);
    }
    function allowance(address _owner, address _spender)public view returns (uint256 remaining) {
        require( _owner != 0x0 && _spender != 0x0 );
        return allowed[_owner][_spender];
    }
    function priceFactor () public view returns (uint256){
        return _bonus_rate;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        uint256 amount = balanceOf[owner];
        balanceOf[newOwner] = amount.add(balanceOf[newOwner]);
        balanceOf[owner] = 0;
        owner = newOwner;
        emit Transfer(owner, newOwner, amount);
    }
}

