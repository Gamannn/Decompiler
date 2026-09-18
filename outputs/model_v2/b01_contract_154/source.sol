pragma solidity ^0.4.18;

contract ICOtoken {
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public icoRatio = 1000;
    uint256 public icoBegintime = 1525708800;
    uint256 public icoEndtime = 1528387200;
    address public icoSender;
    address public icoHolder;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyPayloadSize(uint size) {
       assert(msg.data.length >= size + 4);
       _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        if (_value > allowance[_from][msg.sender]) throw;
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

    if (_to == 0x0) throw;
    if (balanceOf[_from] < _value) throw;
    if (balanceOf[_to] + _value < balanceOf[_to]) throw;
    balanceOf[_from] -= _value;
    balanceOf[_to] += _value;
    Transfer(_from, _to, _value);

    }
    function withdraw () public {
        icoHolder.transfer(this.balance);
        Withdraw(icoHolder, msg.sender, this.balance);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

        require(_to != 0x0);

        require(balanceOf[msg.sender] >= _value);

        require(balanceOf[_to] + _value > balanceOf[_to]);

        balanceOf[msg.sender] -= _value;

        balanceOf[_to] += _value;

        emit Transfer(msg.sender, _to, _value);

        return true;
    }
    function ico() payable external {
    	require(now >= icoBegintime && now <= icoEndtime);

    	uint256 tokens = msg.value * icoRatio / 1 ether;
    	require(tokens > 0 && tokens <= balanceOf[icoSender]);

    	_transfer(icoSender, msg.sender, tokens);
    	emit Transfer(icoSender, msg.sender, msg.value);
    }
}
