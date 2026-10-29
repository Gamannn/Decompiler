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

contract EtherToken {
    using SafeMath for uint256;
    string public name;
    uint8 public decimals;
    string public symbol;
    address public _owner;
    address public dev;
    uint256 private _initialFixedSupply;
    uint256 private _tokensToMine;
    uint256 public _totalSupply;
    mapping(address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyPayloadSize(uint size) {
        require(msg.data.length >= size + 4);
        _;
    }
    modifier onlyOwner {
        require(msg.sender == _owner);
        _;
    }

    function updateTokenBalance(uint256 newBalance) public onlyOwner {
        _totalSupply = _totalSupply.add(newBalance);
    }
    function tokens() view public returns (uint256) {
        return _totalSupply;
    }
    function changeOwner(address newOwner) public onlyOwner {
        _owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public {
        require(balanceOf[msg.sender] >= _value);

        address sender = msg.sender;

        balanceOf[sender] = balanceOf[sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        emit Transfer(sender, _to, _value);
    }
    function transfer(address _to, uint256 _value, bytes _data) public onlyPayloadSize(3 * 32) {
        require(balanceOf[msg.sender] >= _value);

        uint codeLength;

        assembly {
            codeLength := extcodesize(_to)
        }

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        emit Transfer(msg.sender, _to, _value);

        if(codeLength > 0) {
            bytes memory mdata = _data;
            _to.call(mdata);
        }
    }
    function safeWithdrawal(address outAddress, uint256 amount) onlyOwner public {
        uint256 value = amount.mul(1 ether);

        require(value >= this.balance);
        outAddress.transfer(value);
    }
    function changePayRate(uint256 newAmount) public onlyOwner {
        require(newAmount >= 0);
        _tokensToMine = newAmount;
    }
    function () payable public {
        createTokens();
    }
    function createTokens() private {
        require(msg.value > 0);
        uint256 newTokenSupply = msg.value.div(1 ether).mul(_tokensToMine);
        require(_totalSupply.add(newTokenSupply) >= _totalSupply);
        _totalSupply = _totalSupply.sub(_totalSupply).add(newTokenSupply);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(newTokenSupply);
        emit Transfer(this, msg.sender, newTokenSupply);
    }
}
