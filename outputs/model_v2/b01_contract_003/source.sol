pragma solidity ^0.5.16;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

contract NanoDGD {
    using SafeMath for uint256;
    uint256 public weiPerNanoDGD;
    bool public isInitialized;
    address payable private _owner;
    DGD private _dgdTokenContract;
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }
    modifier onlyWhenNotInitialized() {
        require(!isInitialized);
        _;
    }
    modifier onlyWhenInitialized() {
        require(isInitialized);
        _;
    }
}

contract DGD {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    constructor(string memory _name, string memory _symbol, uint8 _decimals, uint256 _totalSupply) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
        totalSupply = _totalSupply;
        balances[msg.sender] = _totalSupply;
        emit Transfer(address(0), msg.sender, _totalSupply);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function weiPerNanoDGD() external view returns (uint256) {
        return weiPerNanoDGD;
    }
    function owner() external view returns (address payable) {
        return _owner;
    }
    function init(uint256 _weiPerNanoDGD, address _dgdTokenAddress) external onlyOwner onlyWhenNotInitialized returns (bool success) {
        require(_weiPerNanoDGD > 0, "rate cannot be zero");
        require(_dgdTokenAddress != address(0), "token address cannot be zero");

        weiPerNanoDGD = _weiPerNanoDGD;
        _dgdTokenContract = DGD(_dgdTokenAddress);
        isInitialized = true;
        return true;
    }
    function () external payable {}
    function isInitialized() external view returns(bool) {
        return isInitialized;
    }
    function dgdTokenContract() external view returns (DGD) {
        return _dgdTokenContract;
    }
}

// dropped 1 malformed fragment(s) from the model output
