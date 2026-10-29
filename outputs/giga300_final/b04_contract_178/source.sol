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

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) public constant returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public constant returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    function transfer(address _to, uint256 _value) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }

}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {

        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function totalRise() public view returns (uint256) {
        return totalRise;
    }
    function sendTokens(address _to, uint256 _amount) public {
        require(owner == msg.sender);
        require(token.balanceOf(this) > _amount);
        token.transfer(_to, _amount);
        tokensToSale = tokensToSale.add(_amount.mul(100).div(price));
    }
    function tokensToSale() public view returns (uint256) {
        return token.balanceOf(this);
    }
    function withdraw() external returns(bool){
        require(owner==msg.sender);
        owner.transfer(this.balance);
    }
    function owner() external view returns (address) {
        return owner;
    }
    function price() public view returns (uint256) {
        return token.balanceOf(this).mul(1 ether).div(tokensToSale);
    }
    function burnUnsold() external returns (uint256) {
        require(msg.sender == owner);
        uint256 burned = token.burnForAddress(address(token));
        token.burn(burned);
        return burned;
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function token() external view returns (BurnableToken) {
        return token;
    }
    function priceWithBonus() public view returns (uint256) {
        return price.mul(100 + bonusPercent).div(100);
    }
    function () external payable {
        buyTokens(msg.value);
    }
    function buyTokens(uint256 _eth) internal {
        uint256 rise = getRise();
        uint256 tokens = _eth.mul(rise).div(price);
        require(tokens <= getMaxTokens());
        token.transfer(msg.sender, tokens);
        price = price.add(_eth.mul(rise).div(tokens));
    }
    function getMaxTokens() internal view returns (uint256) {
        return maxTokens.sub(token.totalSupply());
    }
    function getRise() internal view returns (uint256) {
        return 100 + (totalRise * 100) / maxTotalRise;
    }
}

contract BurnableToken is StandardToken {

    event Burn(address indexed burner, uint256 value);

    function burn(uint256 _value) public {
        require(_value > 0);
        require(_value <= balances[msg.sender]);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(burner, _value);
    }
}

