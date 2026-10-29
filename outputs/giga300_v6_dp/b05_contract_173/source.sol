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

contract Decompiled {
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    mapping(address => uint256);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    mapping(address => mapping(address => uint256));


    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));

        var _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function rate() public view returns (uint256) {
        return rate;
    }
    function decimals() public view returns (uint256 _decimals) {
        return decimals;
    }
    function MAX_SUPPLY() public view returns (uint256) {
        return MAX_SUPPLY;
    }
    function setRate(uint256 _rate) public {
        require(msg.sender == owner);
        rate = _rate;
    }
    function version() external view returns (string) {
        return '1.0';
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function withdrawCoinToOwner(uint256 _amount) public {
        require(msg.sender == owner);

        _transfer(this, msg.sender, _amount);
    }
    function _transfer(address _from, address _to, uint256 _value) internal {
        totalSupply = totalSupply.add(_value);
        balances[_to] += _value;
        Transfer(0, _to, _value);
    }
    function etherProceeds() external {
        require(msg.sender == owner);

        msg.sender.transfer(this.balance);
    }
    function owner() public view returns (address) {
        return owner;
    }
    function symbol() public view returns(string _symbol) {
        return symbol;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function totalFundingSupply() public view returns (uint256) {
        return totalFundingSupply;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () payable public {
        createTokens(msg.sender, msg.value);
        totalFundingSupply = totalFundingSupply.add(msg.value.mul(rate));
    }
    function createTokens(address beneficiary, uint256 weiAmount) internal {
        uint256 tokens = weiAmount.mul(rate);

        require(totalSupply.add(tokens) >= totalSupply);

        totalSupply = totalSupply.add(tokens);
        balances[beneficiary] += tokens;
        Transfer(0, beneficiary, tokens);
    }
}


// dropped 1 malformed fragment(s) from the model output
