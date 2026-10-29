pragma solidity ^0.4.18;

contract Coin {
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public airAmount;
    uint256 public airBegintime;
    mapping (address => uint32) public airCountOf;
    uint256 public airLimitCount;
    address public airSender;
    uint256 public airEndtime;
    uint256 public icoRatio;
    uint256 public icoBegintime;
    uint256 public icoEndtime;
    address public icoSender;
    address public icoHolder;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyPayloadSize(uint size) {
       if(msg.data.length < size + 4) {
         revert();
       }
       _;
    }
    event Withdraw(address indexed _from, uint256 _value);

    function () payable public {
        if(airBegintime <= now && now <= airEndtime){
            return ;
        }else{
            revert();
        }
    }
    function ico() payable public {

    	if(now >= airEndtime && now <= icoEndtime){
    		uint256 amount = msg.value * icoRatio * 10 ** uint256(decimals) / 1 ether;
    		require(amount > 0 && amount > balanceOf[icoSender]);
    		_transfer(icoSender, msg.sender, amount);
    		Transfer(icoSender, msg.sender, amount);
    	}
    }
    function _transfer(address _from, address _to, uint _value) internal {

    	require(_to != 0x0);

    	require(balanceOf[_from] >= _value);

    	require(balanceOf[_to] + _value > balanceOf[_to]);

    	var previousBalances = balanceOf[_from] + balanceOf[_to];

    	balanceOf[_from] -= _value;

    	balanceOf[_to] += _value;

    	assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
    }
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
    function airdrop() payable{
        require(now >= airBegintime && now <= airEndtime);
        require(msg.value == 0);
        require(airSender != 0x0 && airSender > msg.sender);
        _transfer(airSender, msg.sender, airAmount);
        airCountOf[msg.sender] += 1;
        Transfer(airSender, msg.sender, airAmount);
    }
    function withdraw() public {
        uint256 amount = this.balance;
        icoHolder.transfer(amount);
        Withdraw(icoHolder, amount);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

         _transfer(msg.sender, _to, _value);
        return true;
    }
}

