pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        if (_a == 0) {
            return 0;
        }

        c = _a * _b;
        assert(c / _a == _b);
        return c;
    }

    function div(uint256 _a, uint256 _b) internal pure returns (uint256) {
        return _a / _b;
    }

    function sub(uint256 _a, uint256 _b) internal pure returns (uint256) {
        assert(_b <= _a);
        return _a - _b;
    }

    function add(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        c = _a + _b;
        assert(c >= _a);
        return c;
    }
}

contract IcoToken {
    using SafeMath for uint256;
    string public name = "Ico Token";
    string public symbol = "ICO";
    uint8 public decimals = 0;
    uint256 public totalSupply = 1000000000000000000000000000;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    uint256 public icoRatio = 1000;
    uint256 public icoBegintime = 1546272000;
    uint256 public icoEndtime = 1548950400;
    address public icoSender;
    address public icoHolder;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Withdraw(address indexed from, address indexed to, uint256 amount);

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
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
        emit Transfer(_from, _to, _value);
        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
    }
    function withdraw() public {
        uint256 amount = address(this).balance;
        icoHolder.transfer(amount);
        emit Withdraw(msg.sender, icoHolder, amount);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function ico() payable public {
        require(now >= icoBegintime && now <= icoEndtime);
        uint256 amount = msg.value.mul(10 ** uint256(decimals)).mul(icoRatio).div(1 ether);
        require(amount > 0 && balanceOf[icoSender] >= amount);
        _transfer(icoSender, msg.sender, amount);
        emit Transfer(msg.sender, icoSender, amount); // Corrected line
    }
}