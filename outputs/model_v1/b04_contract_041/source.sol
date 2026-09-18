pragma solidity ^0.4.18;

contract BitCoin {
    address public owner;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    string public constant name = "Bit Coin";
    string public constant symbol = "BTC";
    string public constant standard = "Token 0.1";
    uint8 public constant decimals = 18;
    bool public isKilled = false;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier notKilled() {
        require(!isKilled);
        _;
    }

    function withdraw() external onlyOwner {
        require(owner.send(this.balance));
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function changeOwner(address newOwner) external onlyOwner {
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public notKilled {
        require(balances[msg.sender] >= _value);
        balances[msg.sender] -= _value;
        balances[_to] += _value;
        emit Transfer(msg.sender, _to, _value);
    }
    function killMe() external onlyOwner {
        selfdestruct(owner);
    }
    function () payable public notKilled {
        require(balances[address(this)] > 0);

        if (balances[msg.sender] <= 0 && msg.value * 1 ether / balances[address(this)] > balances[address(this)]) {
            balances[address(this)] -= balances[address(this)];
            msg.sender.transfer(msg.value);
        } else {
            uint256 amount = msg.value * 1 ether / balances[address(this)];
            balances[msg.sender] += amount;
            balances[address(this)] -= amount;
            Transfer(address(this), msg.sender, amount);
        }

        require(balances[address(this)] > 0);
    }
}
