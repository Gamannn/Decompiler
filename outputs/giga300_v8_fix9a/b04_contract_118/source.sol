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

contract BITRON_COIN {
    using SafeMath for uint256;
    string constant public name = "Bitron coin";
    string constant public symbol = "BTO";
    uint8 constant public decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    address public owner;
    uint256 public _price_tokn = 1000000000000000000;
    bool private stopped = false;
    address private stopper;
    uint256 public postico_startdate;
    uint256 private _start_date_postico = 1546300800;
    uint256 private _end_date_postico = 1548979200;
    uint256 private _bonus_end_date = 1549584000;
    uint256 public priceFactor = 100;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) allowed;
    uint256 public bonus = 0;
    Stages public stage;
    enum Stages {
        ICO,
        PAUSED,
        STOPPED
    }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier atStage(Stages _stage) {
        require(stage == _stage);
        _;
    }
    modifier stopInEmergency { if (!stopped) _; }
    modifier onlyInEmergency { if (stopped) _; }

    function () payable public atStage(Stages.STOPPED) stopInEmergency {
        _price_tokn = msg.value.mul(priceFactor).div(_price_tokn);
        mintTokens(msg.sender, _price_tokn);
    }
    function mintTokens(address target, uint256 mintedAmount) internal {
        require(target != address(0));
        require(balanceOf[this] >= mintedAmount && mintedAmount > 0);
        balanceOf[this] = balanceOf[this].sub(mintedAmount);
        balanceOf[target] = balanceOf[target].add(mintedAmount);
        emit Transfer(this, target, mintedAmount);
    }
    function end_ICO() external onlyOwner {
        stage = Stages.STOPPED;
        uint256 tokens_sold = balanceOf[address(this)];
        balanceOf[this] = balanceOf[this].add(balanceOf[address(this)]);
        balanceOf[owner] = 0;
        emit Transfer(address(this), owner, tokens_sold);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(_spender != address(0));
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function setpricefactor(uint256 new_price_factor) public onlyOwner {
        priceFactor = new_price_factor;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(balanceOf[_from] >= _value && allowed[_from][msg.sender] >= _value && _value > 0);

        balanceOf[_from] = balanceOf[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function drain() external onlyOwner {
        address(owner).transfer(this.balance);
    }
    function _totalsupply() public view returns (uint256) {
        return totalSupply;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(balanceOf[msg.sender] >= _value && _value >= 0);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function ResumeICO() external onlyOwner {
        stopped = false;
    }
    function PauseICO() external onlyOwner {
        stopped = true;
    }
    function start_POSTICO() external onlyOwner atStage(Stages.ICO) {
        stage = Stages.PAUSED;
        stopped = false;
        postico_startdate = 1546300800;
        _start_date_postico = 1546300800;
        _end_date_postico = 1548979200;
        _price_tokn = 1000000000000000000;
        balanceOf[address(this)] = _price_tokn;
        postico_startdate = now;
        _end_date_postico = now + 7 days;
        _price_tokn = 5;
        emit Transfer(address(0), address(this), _price_tokn);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        require( _owner != 0x0 && _spender != 0x0 );
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        balanceOf[owner] = balanceOf[owner].add(balanceOf[newOwner]);
        balanceOf[newOwner] = 0;
        owner = newOwner;
        emit Transfer(owner, msg.sender, balanceOf[owner]);
    }
}

