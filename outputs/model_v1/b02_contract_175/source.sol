pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract BitCoinToken {
    using SafeMath for uint;
    address public owner;
    address public newOwner;
    uint public totalSupply;
    mapping(address => uint) balances;
    string public constant name = "BitCoin Token";
    string public constant symbol = "BTC";
    string public constant standard = "ERC20";
    uint public constant decimals = 18;
    bool public is_owner_confirmed = false;
    event Transfer(address indexed _from, address indexed _to, uint _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyNewOwner {
        require(msg.sender == newOwner);
        _;
    }
    modifier onlyConfirmedOwner {
        require(is_owner_confirmed);
        _;
    }

    function balanceOf(address _owner) public view returns(uint){
        return balances[_owner];
    }
    function changeOwner(address _newOwner) external onlyOwner {
        require(_newOwner != address(0));
        newOwner = _newOwner;
    }
    function transfer(address _to, uint _value) public {
        require(balances[msg.sender] >= _value);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
    }
    function killMe() external onlyOwner {
        selfdestruct(owner);
    }
    function confirmOwner() external onlyNewOwner {
        owner = newOwner;
        newOwner = address(0);
    }
    function withdraw_all() onlyOwner public {
        owner.transfer(this.balance);
    }
}
