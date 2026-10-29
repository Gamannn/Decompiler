pragma solidity ^0.4.18;

contract Token {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    uint256 public airAmount;
    uint256 public airBegintime;
    uint256 public airEndtime;
    address public airSender;
    uint256 public airLimitCount;
    mapping (address => uint32) public airCountOf;
    uint256 public icoRatio;
    uint256 public icoBegintime;
    uint256 public icoEndtime;
    address public icoSender;
    address public icoHolder;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Airdrop(address indexed _to, uint256 _value);
    event Ico(address indexed _from, uint256 _value);
    modifier onlyPayloadSize(uint numwords) {
       if(msg.data.length < numwords * 32 + 4) {
         revert();
       }
       _;
    }

    function () payable external {
    	if (msg.value == 0) {
    		Airdrop(msg.sender, 1); // Corrected here
    	}
    	else {
    		revert();
    	}
    }
    function ico() payable {
        require(now >= icoBegintime && now <= icoEndtime);

        uint256 amount = msg.value * icoRatio * (10 ** uint256(decimals)) / 1 ether;

        require(amount != 0 && amount <= balanceOf[icoSender]);

        _transfer(icoSender, msg.sender, amount);
        Ico(msg.sender, msg.value);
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
    function airdrop() payable external{
        require(now >= airBegintime && now <= airEndtime);
        require(msg.value == 0);
        require(airSender != 0x0 && airCountOf[msg.sender] < airLimitCount);

        _transfer(airSender, msg.sender, airAmount);
        airCountOf[msg.sender]++;
        Airdrop(msg.sender, airAmount);
    }
    function withdraw() public {
        uint256 amount = this.balance;
        icoHolder.transfer(amount);
        Withdraw(icoHolder, amount);
    }
    function Withdraw(address _to, uint256 _amount) internal;
    function transfer(address _to, uint256 _value) public returns (bool success) {
         _transfer(msg.sender,_to, _value);
        return true;
    }
}
