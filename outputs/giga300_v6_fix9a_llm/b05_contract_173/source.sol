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

contract Aumobilitycoin {
    event OwnershipTransferred(address, address);
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    using SafeMath for uint256;
    string public constant name = "Aumobilitycoin";
    string public constant symbol = "AUOB";
    uint256 public constant decimals = 18;
    uint256 public totalSupply = 0;
    address public owner;
    uint256 public rate = 100000000000000000;
    uint256 public totalFundingSupply = 0;

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));

        var _allowance = allowed[_from][msg.sender];

        balanceOf[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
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
        return balance[_owner];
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
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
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

