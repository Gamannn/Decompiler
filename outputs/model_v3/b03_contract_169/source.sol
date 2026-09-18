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

contract CryptoCats {
    using SafeMath for uint256;
    string public name;
    uint8 public decimals;
    string public symbol;
    address public _owner;
    address public dev;
    uint256 private _initialFixedSupply;
    uint256 private _initialVariableSupply;
    uint256 public tokens;
    uint256 public _totalSupply;
    mapping(address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        require(msg.sender == _owner);
        _;
    }

    function balanceOf(address who) public view returns (uint256) {
        return balanceOf[who];
    }
    function updateTokenBalance(uint256 newTokens) public onlyOwner {
        tokens = tokens.add(newTokens);
    }
    function changeOwner(address newOwner) public onlyOwner {
        _owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public {
        require(balanceOf[msg.sender] >= _value);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        emit Transfer(msg.sender, _to, _value);
    }
    function transfer(address to, uint256 amount, bytes data) public {
        require(balanceOf[msg.sender] >= amount);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
        balanceOf[to] = balanceOf[to].add(amount);

        emit Transfer(msg.sender, to, amount);
    }
    function safeWithdrawal(address targetAddress, uint256 amountInWei) public onlyOwner {
        uint256 amountInFinney = amountInWei.mul(10**15);

        require(amountInFinney.mul(tokens) < this.balance);
        targetAddress.transfer(amountInWei);
    }
    function changePayRate(uint256 newFixedRate) public onlyOwner {
        require(newFixedRate >= 0);
        _initialFixedSupply = newFixedRate;
    }
    function () payable public {
        updateTokenBalance(0);
    }
}
