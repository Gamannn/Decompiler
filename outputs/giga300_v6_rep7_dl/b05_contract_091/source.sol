pragma solidity ^0.4.18;

contract Token {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public icoRatio;
    uint256 public icoEndtime;
    address public icoSender;
    address public icoHolder;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(_to != 0x0);

        require(balanceOf[_from] >= _value);

        require(balanceOf[_to] + _value > balanceOf[_to]);

        uint previousBalances = balanceOf[_from] + balanceOf[_to];

        balanceOf[_from] -= _value;

        balanceOf[_to] += _value;
        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);

        Transfer(_from, _to, _value);
    }
    function withdraw () public{
        uint256 weiAmount = this.balance;
        icoHolder.transfer(weiAmount);
        Withdraw( msg.sender , icoHolder , weiAmount );
    }
    function Withdraw(address indexed sender , address indexed receiver , uint256 weiAmount ) internal ;
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function () payable{
    	if(block.timestamp > icoEndtime) throw;
    	uint256 tokens = msg.value * icoRatio * (10 ** uint256(decimals)) / 1 ether;
    	if(tokens == 0 || balanceOf[icoSender] < tokens) throw;
    	_transfer(icoSender, msg.sender, tokens);
    	Transfer(msg.sender, msg.value);
    }
}

