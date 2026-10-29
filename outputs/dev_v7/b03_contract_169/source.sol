pragma solidity ^0.4.18;

contract EtherToken {
    string public name;
    uint8 public decimals;
    string public symbol;
    address public _owner;
    address public dev;
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256 public _totalSupply;
    uint256 public tokens;
    uint256 constant payRate = 1000000000000000000;
    mapping (address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner{
        require(msg.sender == _owner);
        _;
    }

    function updateTokenBalance(uint256 newTokens) public onlyOwner {
        tokens = add(tokens,newTokens);
    }
    function add(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function changeOwner(address newOwner) onlyOwner public {
        _owner = newOwner;
    }
    function transfer(address _to, uint256 _value)public {

        require(balanceOf[msg.sender] >= _value);

        address customerAddress = msg.sender;

        uint256 payment = sub(balanceOf[customerAddress], _value);

        balanceOf[customerAddress] = payment;

        balanceOf[_to] = add(balanceOf[_to], _value);

        Transfer(customerAddress, _to, _value);
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
      assert(b <= a);
      return a - b;
    }
    function transfer(address _to, uint256 _value, bytes _data) public {

        require(balanceOf[msg.sender] >= _value);

        balanceOf[msg.sender] = sub(balanceOf[msg.sender], _value);
        balanceOf[_to] = add(balanceOf[_to], _value);

        emit Transfer(msg.sender, _to, _value);
    }
    function safeWithdrawal(address receiver, uint amount) onlyOwner public {

        uint withdrawalAmount = amount * payRate;
        require(this.balance >= withdrawalAmount);

        receiver.transfer(withdrawalAmount);
    }
    function changePayRate(uint256 newPayRate) onlyOwner {
        require(newPayRate >= 0);
        payRate = newPayRate;
    }
    function () payable public {
        bytes memory empty = "";
        createTokens(empty);
    }
    function createTokens(bytes _data) internal returns (uint256){
        uint256 amount = msg.value / 1 ether;
        tokens = amount;
        require(tokens < (_totalSupply * payRate));
        tokens = sub(_totalSupply * payRate, tokens);
        balanceOf[msg.sender] = add(balanceOf[msg.sender], tokens);
        Transfer(this, msg.sender, tokens);
        return tokens;
    }
}

