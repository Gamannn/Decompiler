pragma solidity ^0.4.18;

contract BitCoinToken {
    string public name;
    string public symbol;
    uint256 public decimals;
    uint256 public totalSupply;
    uint256 public _totalSupply;
    uint256 public tokens;
    uint256 public oneEth;
    address public owner;
    bool public stopped;
    address public ethFundMain;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier stopInEmergency {if (!stopped) _;}

    function () payable stopInEmergency {

        if ((msg.sender != owner) && (msg.value >= 0.001 ether) && (now <= icoEndDate()) && (stopped == false)) {

            tokens = tokens * _totalSupply / 10**decimals;

            balanceOf[msg.sender] += tokens;
            balanceOf[owner] -= tokens;

            Transfer(owner, msg.sender, tokens);

        } else revert();
    }
    function approve(address _spender, uint256 _value) returns (bool success) {

        require(_spender != 0);

        tokens = _value * 10 ** decimals;

        allowed[msg.sender][_spender] = tokens;

        Approval(msg.sender, _spender, tokens);

        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        require(_to != 0x0);

        tokens = _value * 10 ** decimals;

        if (balanceOf[_from] >= tokens && allowed[_from][msg.sender] >= tokens && tokens >= 0) {
            balanceOf[_from] -= tokens;
            allowed[_from][msg.sender] -= tokens;
            balanceOf[_to] += tokens;
            Transfer(_from, _to, tokens);
            return true;
        } else { revert(); }
    }
    function icoEndDate () constant returns (uint256 timestamp) {
        return oneEth;
    }
    function drain () onlyOwner {
        ethFundMain.transfer(this.balance);
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
    require(_to != owner);

    tokens = _value * 10 ** decimals;

    balanceOf[_to] += tokens;
    balanceOf[owner] -= tokens;
    Transfer(owner, _to, tokens);
    return true;
    }
    function ResumeICO () onlyOwner {
        stopped = false;
    }
    function PauseICO() onlyOwner {
        stopped = true;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
          require( _owner != 0x0 && _spender != 0x0 );
          return allowed[_owner][_spender];
    }
}

