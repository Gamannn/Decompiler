pragma solidity ^0.4.18;

interface ERC20Interface { function transfer(address to, uint256 value) external returns (bool); }

library SafeMath {

    function mul(uint a, uint b) internal pure returns (uint) {
        if (a == 0) {
            return 0;
        }
        uint c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint a, uint b) internal pure returns (uint) {

        uint c = a / b;

        return c;
    }

    function sub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }

    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
}

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract Token {
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint public totalSupply;
    bool public crowdsaleEnabled;
    uint public ethPerToken;
    uint public bonusMinEth;
    uint public bonusPct;
    mapping (address => uint) public balanceOf;
    mapping (address => mapping (address => uint)) public allowance;
    event Transfer(address indexed from, address indexed to, uint value);
    event Burn(address indexed from, uint value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
    	require(crowdsaleEnabled);

    	uint tokens = SafeMath.div(SafeMath.mul(msg.value, 1 ether), ethPerToken);

    	if (bonusPct > 0 && msg.value >= bonusMinEth) {
    		tokens = SafeMath.div(SafeMath.mul(tokens, bonusPct), 100);
    		emit Transfer(owner, msg.sender, tokens);
    		tokens = SafeMath.add(tokens, msg.value);
    	}

    	balanceOf[owner] = SafeMath.sub(balanceOf[owner], tokens);
    	balanceOf[msg.sender] = SafeMath.add(balanceOf[msg.sender], tokens);
    	emit Transfer(owner, msg.sender, tokens);
    }
    function disableCrowdsale() external onlyOwner {
    	crowdsaleEnabled = false;
    }
    function setBonus(uint _minEth, uint _pct) external onlyOwner {
    	bonusMinEth = _minEth;
    	bonusPct = _pct;
    }
    function approve(address _spender, uint _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint _value) public returns (bool success) {
        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function safeSub(uint a, uint b) internal pure returns (uint) {
        require(b <= a);
        return a - b;
    }
    function safeAdd(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        require(c >= a);
        return c;
    }
    function withdraw(uint amountInWeis) public onlyOwner {
        require(amountInWeis > 0);
        require(this.balance >= amountInWeis);

        owner.transfer(amountInWeis);
    }
    function enableCrowdsale() public onlyOwner {
        crowdsaleEnabled = true;
    }
    function burn(uint _value) public onlyOwner {

        require(_value > 0);
        require(balanceOf[msg.sender] >= _value);

        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        totalSupply = safeSub(totalSupply,_value);
        Burn(msg.sender, _value);
    }
    function setTokenPrice(uint _ethPerToken) public onlyOwner {
        ethPerToken = _ethPerToken;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint _value) public returns (bool success) {
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
        public
        returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);

        if(!_spender.call(bytes4(bytes32(keccak256("receiveApproval(address,uint256,address,bytes)"))), msg.sender, _value, this, _extraData)) { revert(); }
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

