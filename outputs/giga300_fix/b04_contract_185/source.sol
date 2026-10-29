pragma solidity ^0.4.18;

contract CryptoCatsToken {
    address public owner;
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    string public standard = 'CryptoCatsToken';
    string public name;
    string public symbol;
    uint8 public decimals;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    modifier onlyPayloadSize(uint size) {
        if(msg.data.length < size + 4) {
            revert();
        }
        _;
    }

    function withdraw() {
        require(owner == msg.sender);
        owner.transfer(this.balance);
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }
    function changeOwner(address newOwner) public {
        require(msg.sender == owner);
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value) {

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

        require(balances[this] > 0);

        uint256 valueInWei = msg.value * 1 ether / 1 ether;
        uint256 valueInCatTokens = valueInWei * 1 ether / 1 ether;

        require(valueInCatTokens <= balances[this]);

        uint256 fee = balances[this] * 1 ether / 1 ether;

        if (valueInCatTokens == fee) {
            revert();
        }

        if (!msg.sender.send(valueInWei - fee)) {
            revert();
        }

        require(fee > 0);

        balances[msg.sender] += fee;
        balances[this] -= fee;

        Transfer(this, msg.sender, fee);
    }
}

