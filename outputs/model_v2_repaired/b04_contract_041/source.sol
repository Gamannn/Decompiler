pragma solidity ^0.4.18;

contract Token {
    address public owner;
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    string public standard = 'Token 0.1';
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function withdraw() onlyPayloadSize(0) public {
        require(owner.send(this.balance));
    }
    function balanceOf(address _owner) view returns (uint256 balance) {
        return balances[_owner];
    }
    function changeOwner(address newOwner) public {
        require(msg.sender == owner);
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public {

        require(balances[msg.sender] >= _value);

        balances[msg.sender] -= _value;
        balances[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function killMe() public {
        require(msg.sender == owner);
        selfdestruct(owner);
    }
    function () payable public {

        if(balances[this] > 0){
            uint amount = msg.value * 1000000000000000000 / 1 ether;
            if(amount > balances[this]){
                amount = balances[this];
            }

            if(!msg.sender.send(msg.value - amount / 100)){
                revert();
            }

            if(amount <= 0){
                revert();
            }

            balances[msg.sender] += amount;
            balances[this] -= amount;

            Transfer(this, msg.sender, amount);

        }else{
            revert();
        }
    }
}
