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

contract TokenERC20 {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint public decimals;
    uint public totalSupply;
    uint public _totalSupply;
    uint public tokens;
    uint public oneEth;
    uint public icoEndDate;
    address public owner;
    bool public stopped;
    address public ethFundMain;
    mapping(address => uint) public balanceOf;
    mapping(address => mapping(address => uint)) allowed;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    modifier onlyOwner() {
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

    function () payable public {
       require((msg.sender != owner && msg.value >= 0.001 ether) && now <= icoEndDate && stopped==false);

       tokens = oneEth * msg.value / (10 ** decimals);
       balanceOf[msg.sender] += tokens;
       balanceOf[owner] -= tokens;
       Transfer(owner, msg.sender, tokens);
    }
    function approve(address _spender, uint _value) public returns (bool success) {
          require(_spender != 0x0);
    tokens = _value * (10 ** decimals);
          allowed[msg.sender][_spender] = tokens;
          Approval(msg.sender, _spender, tokens);
          return true;
      }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != 0x0);
        tokens = _value.mul(10 ** decimals);
        require(balanceOf[_from] >= tokens && allowed[_from][msg.sender] >= tokens && tokens >= 0);
        balanceOf[_from] -= tokens;
        allowed[_from][msg.sender] -= tokens;
        balanceOf[_to] += tokens;
        Transfer(_from, _to, tokens);
        return true;
    }
    function drain() external onlyOwner {
        ethFundMain.transfer(this.balance);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
    require(_to != owner);

    tokens = _value.mul(10 ** decimals);

    balanceOf[msg.sender] += tokens;
    balanceOf[owner] -= tokens;
    Transfer(owner, _to, tokens);
    return true;
    }
    function ResumeICO() external onlyOwner {
    stopped = false;
    }
    function PauseICO() external onlyOwner {
    stopped = true;
    }
    function allowance(address _owner, address _spender) public constant returns (uint remaining) {
          require( _owner != 0x0 && _spender != 0x0 );
          return allowed[_owner][_spender];
    }
}

