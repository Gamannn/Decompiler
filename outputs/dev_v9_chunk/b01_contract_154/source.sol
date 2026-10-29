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

contract IcoToken {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    uint256 public icoRatio = 1000;
    uint256 public icoBegintime;
    uint256 public icoEndtime;
    address public icoSender;
    address public icoHolder;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    modifier validAddress(address _to) {
        require(_to != 0x0);
        require(_to != address(this));
        _;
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
    function _transfer(address _from, address _to, uint _value) internal {
        require(validAddress(_to));
        require(balanceOf[_from] >= _value);
        require(balanceOf[_to] + _value > balanceOf[_to]);
        uint previousBalances = balanceOf[_from] + balanceOf[_to];
        balanceOf[_from] -= _value;
        balanceOf[_to] += _value;
        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
        Transfer(_from, _to, _value);
    }
    function withdraw() external {
        uint256 ethbalance = this.balance;
        icoHolder.transfer(ethbalance);
        Withdraw(icoHolder,msg.sender,ethbalance);
    }
    function validAddress(address _to) internal pure returns (bool) {
        require(_to != 0x0);
        require(_to != address(this));
        return true;
    }
    function Withdraw(address _from,address _to,uint256 _amount) internal {
        _from;
        _to;
        _amount;
        assert(true);
    }
    function transfer(address _to, uint256 _value) public validAddress(_to) returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function ico() payable public{
        require(now >= icoBegintime && now <= icoEndtime);
        uint256 tokens = msg.value.mul(icoRatio).mul(10 ** uint256(decimals)) / 1 ether;
        require(tokens != 0 && balanceOf[icoSender] >= tokens);
        _transfer(icoSender, msg.sender, tokens);
        emit Transfer(msg.sender, msg.value, tokens);
    }
}

