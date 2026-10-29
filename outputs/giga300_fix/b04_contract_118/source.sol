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

contract BTFO {
    using SafeMath for uint256;
    string public constant name = "Bright coin";
    string public constant symbol = "BTFO";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 1000000000 * 1 ether;
    address public owner;
    uint256 public _price_tokn = 1000;
    bool private paused = false;
    address private admin = msg.sender;
    uint256 public postico_startdate;
    uint256 private _start_date_postico;
    uint256 private _end_date_postico;
    uint256 private _max_amount_postico;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    uint256 public bonus = 0;
    Stage public stage = Stage.PREICO;
    enum Stage {PREICO, POSTICO, ICO}
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused {
      require(paused);
      _;
    }

    function () payable public{
    	require(stage == Stage.ICO);
    	require(paused == false || msg.sender == owner);
    	_price_tokn = totalSupply.sub(_price_tokn).div(1 ether);
    	balances[msg.sender] = _price_tokn.mul(msg.value);
    	assert(balances[msg.sender] >= _price_tokn);
    	balances[this] = balances[this].sub(balances[msg.sender]);
    	balances[msg.sender] = balances[msg.sender].add(balances[msg.sender]);
    	Transfer(this, msg.sender, _price_tokn.mul(msg.value));
    }
    function end_ICO () public onlyOwner {
        stage = Stage.ICO;
        uint256 amount_to_owner = balances[this];
        balances[owner] = balances[owner].add(amount_to_owner);
        balances[this] = 0;
        Transfer(this, owner, amount_to_owner);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
    require(_spender != address(0));
    allowed[msg.sender][_spender] = _value;
    Approval(msg.sender, _spender, _value);
    return true;
    }
    function setpricefactor(uint256 new_price_factor) public onlyOwner{
        _price_tokn = new_price_factor;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));

        require(balances[_from] >= _value && allowed[_from][msg.sender] >= _value && _value >= 0);

        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);

        Transfer(_from, _to, _value);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function drain() external onlyOwner{
        admin.transfer(this.balance);
    }
    function _totalsupply() public view returns (uint256){
        return totalSupply;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(balances[msg.sender] >= _value && _value >= 0);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function ResumeICO () external onlyOwner {
        paused = false;
    }
    function PauseICO() external onlyOwner{
        paused = true;
    }
    function start_POSTICO () public onlyOwner {
    	require(stage == Stage.PREICO);
    	stage = Stage.POSTICO;
    	admin = 0x0;
    	_max_amount_postico = 10000000 * 1 ether;
    	balances[address(this)] = _max_amount_postico;
    	postico_startdate = now;
    	_start_date_postico = now + 1 days;
    	_end_date_postico = _start_date_postico + 1 weeks;
    	_price_tokn = 5;
    	emit Transfer(0x0, address(this), _max_amount_postico);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        require(_owner != address(0));
        require(_spender != address(0));

        return allowed[_owner][_spender];
    }
    function priceFactor() public view returns (uint256){
        return _max_amount_postico;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      balances[newOwner] = balances[owner].add(balances[owner]);
      balances[owner] = 0;
      owner = newOwner;
      Transfer(owner, newOwner, balances[newOwner]);
    }
}

