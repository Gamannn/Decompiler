pragma solidity ^0.4.18;

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) public constant returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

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

contract KyberNetworkProxy {
    function getRate(address tokenSrc, address tokenDest, uint256 amount, uint256 options) public view returns(uint256);
    function trade(address tokenSrc, uint256 amount, address tokenDest, address wallet, uint256 minConversionRate, uint256 options) public payable returns(bool);
}

contract BurnableERC20Proxy {
    address public owner;
    KyberNetworkProxy public kyberContract;
    BurnableToken public destErc20;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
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

        require(_value <= balances[_from]);
        require(_value <= _allowance);

        balances[_from] -= _value;
        balances[_to] += _value;
        allowed[_from][msg.sender] -= _value;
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
    function destroy() onlyOwner public {
        selfdestruct(owner);
    }
    function setKyberNetworkContract(address _kyberNetworkAddress) public onlyOwner {
        kyberContract = KyberNetworkProxy(_kyberNetworkAddress);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function destroyAndSend(address _recipient) onlyOwner public {
        selfdestruct(_recipient);
    }
    function () public payable {}
    function burn(uint256 _amount, uint256 _minRate, uint256 _options) public payable returns (uint256) {
        require(this.balance >= _amount && _amount >= this.balance);

        uint256 rate = kyberContract.getRate(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee, address(destErc20), _amount, _options);

        require(rate >= _minRate);

        bool success = kyberContract.trade.value(_amount)(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee, _amount, address(destErc20), msg.sender, rate, _options);

        require(success);

        return rate;
    }
}

contract BurnableToken is StandardToken {

    event Burn(address indexed from, uint256 value);

    function burn(address _from, uint256 _value) external returns (bool success) {
        require(_value > 0);
        require(balanceOf[_from] >= _value);
        balanceOf[_from] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);
        return true;
    }
}

