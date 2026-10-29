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

contract Coin {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    uint256 public airAmount;
    uint256 public airBegintime;
    uint256 public airEndtime;
    address public airSender;
    uint256 public airLimitCount;
    mapping(address => uint32) public airCountOf;
    uint256 public icoRatio;
    uint256 public icoBegintime;
    uint256 public icoEndtime;
    address public icoSender;
    address public icoHolder;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    event Airdrop(address indexed from, address indexed to, uint256 value);
    modifier onlyPayloadSize(uint size) {
       require(msg.data.length >= size + 4);
       _;
    }

    function () payable public {
        ico();
    }
    function ico() payable public {
        require(now >= airBegintime && now <= airEndtime);
        uint256 amount = msg.value * icoRatio * 10 ** uint256(decimals) / 1 ether;
        require(amount > 0);
        require(balanceOf[icoSender] >= amount);

        _transfer(icoSender, msg.sender, amount);
        emit Transfer(icoSender, msg.sender, amount);
    }
    function _transfer(address _from, address _to, uint _value) internal {
        require(_to != address(0));
        require(balanceOf[_from] >= _value);
        require(balanceOf[_to] + _value > balanceOf[_to]);

        balanceOf[_from] -= _value;
        balanceOf[_to] += _value;
        emit Transfer(_from, _to, _value);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address from, address to, uint256 tokens) public returns (bool success) {
        require(tokens <= allowance[from][msg.sender]);
        allowance[from][msg.sender] -= tokens;
        _transfer(from, to, tokens);
        return true;
    }
    function airdrop() payable public {
        require(now >= airBegintime && now <= airEndtime);
        require(msg.value == 0);
        require(airSender != address(0));
        require(airCountOf[msg.sender] < airLimitCount);

        _transfer(airSender, msg.sender, airAmount);
        airCountOf[msg.sender]++;
        emit Airdrop(msg.sender, msg.sender, airAmount);
    }
    function withdraw() public {
        uint256 amount = address(this).balance;
        icoHolder.transfer(amount);
        emit Transfer(msg.sender, icoHolder, amount);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        _transfer(msg.sender, _to, _value);
        return true;
    }
}

