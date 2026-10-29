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

contract DigtalHuntToken {
    event Approval(address indexed owner, address indexed spender, uint256 value);
    using SafeMath for uint256;
    string public constant name = "Digital Hunt Token";
    string public constant symbol = "DHT";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 1000000000000000000000000000;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public ETHBalance;
    address public contract_owner_address;
    bool isContractOwner = false;
    uint256 public start_sale;
    uint256 public presalePeriod;
    address public affiliateAddress;
    uint256 public maxAmountPresale_USD = 100000000000000000000000000;
    uint256 public soldAmount_USD = 0;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    modifier onlyContractOwner(){
    	if(isContractOwner){
    		_;
    	}else{
    		revert();
    	}
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferSale(address _to, uint256 _value, uint256 _USD, uint256 _ETH) public returns(bool success){
    	require(_to != address(0));
    	require(_value <= balanceOf[msg.sender]);
    	balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
    	soldAmount_USD += _USD;
    	return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
    	require(_to != address(0));
    	require(_value <= balanceOf[_from]);
    	require(_value <= allowance[_from][msg.sender]);

    	balanceOf[_from] = balanceOf[_from].sub(_value);
    	balanceOf[_to] = balanceOf[_to].add(_value);

    	allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
    	emit Transfer(_from, _to, _value);
    	return true;
    }
    function burn(uint256 _value) public {
        require(_value <= balanceOf[msg.sender]);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        emit Burn(msg.sender, _value);
    }
    function depositContrac(uint256 _value) payable public returns(bool success){
    	allowance[msg.sender][this] = _value;
    	msg.sender.transfer(_value);
    	return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
    	require(_to != address(0));
    	require(_value <= balanceOf[msg.sender]);
    	balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
    	balanceOf[_to] = balanceOf[_to].add(_value);
    	emit Transfer(msg.sender, _to, _value);
    	return true;
    }
    function refund(address _recipient) public returns(bool success){
    	require(address(this).balance > 0);
    	uint256 ethValue = ETHBalance[_recipient];
    	uint256 tokenValue = balanceOf[_recipient];

    	require((now > (start_sale + presalePeriod*1 hours)) && (soldAmount_USD < maxAmountPresale_USD));
    	require(ethValue > 0);
    	require(tokenValue > 0);

    	balanceOf[_recipient] = balanceOf[_recipient].sub(tokenValue);
    	balanceOf[contract_owner_address] = balanceOf[contract_owner_address].add(tokenValue);
    	ETHBalance[_recipient] = 0;

    	_recipient.transfer(ethValue);
    	return true;
    }
}

