pragma solidity ^0.4.18;

contract EthToken {
    string public name;
    string public symbol;
    uint public decimals;
    uint public _totalSupply;
    uint public totalSupply;
    uint public tokens;
    uint public oneEth;
    uint public icoEndDate;
    address public owner;
    bool public stopped;
    address public ethFundMain;
    mapping(address => uint) balances;
    mapping(address => mapping(address => uint)) allowed;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    modifier onlyPayloadSize(uint size) {
        if(msg.data.length < size + 4) {
            revert();
        }
        _;
    }

    function () payable external {

        if(msg.sender == owner && msg.value >= 0.1 ether && now > icoEndDate && stopped == false){
            tokens = tokens * 10;
            balances[msg.sender] += tokens;
            _totalSupply -= tokens;
            Transfer(owner, msg.sender, tokens);
        } else {
            revert();
        }

    }
    function approve(address _spender, uint _value) public returns(bool success) {
        require(_spender != address(0));
        allowed[msg.sender][_spender] = _value * 10 ** decimals;
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function transferFrom(address _from, address _to, uint _value) public returns(bool success) {
        require(_to != address(0));
        tokens = _value * 10 ** decimals;
        require(balances[_from] >= tokens && allowed[_from][msg.sender] >= tokens && tokens >= 0);
        balances[_from] -= tokens;
        allowed[_from][msg.sender] -= tokens;
        balances[_to] += tokens;
        Transfer(_from, _to, tokens);
        return true;
    }
    function balanceOf(address _owner) view public returns (uint balance) {
        return balances[_owner];
    }
    function drain() external {
    	require(msg.sender == owner);
    	ethFundMain.transfer(this.balance);
    }
    function transfer(address _to, uint _value) public returns(bool success) {
        require(_to != owner);
        _totalSupply += _value * 10 ** decimals;
        balances[_to] += _value;
        balances[owner] -= _value;
        Transfer(owner, _to, _value);
    }
    function ResumeICO() external {
    	require(msg.sender == owner);
    	stopped = false;
    }
    function PauseICO() external {
    	require(msg.sender == owner);
    	stopped = true;
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
        require(_owner != 0x0 && _spender != 0x0);
        return allowed[_owner][_spender];
    }
}

