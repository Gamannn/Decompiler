pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract Token {
    address public owner;
    bool public ownershipTransferAllowed = false;
    string public name = "Token";
    string public symbol = "TKN";
    uint8 public decimals = 18;
    uint256 public totalSupply = 0;
    uint256 public minimumPayout = 100 finney;
    uint256 public sellPrice = 0;
    uint256 public buyPrice = 0;
    uint256 public lastBuyTime = 0;
    uint256 public lastSellTime = 0;
    uint256 public lastSaveTime = 0;
    uint256 public lastRestoreTime = 0;
    uint256 public sellPrice = 0;
    uint256 public buyPrice = 0;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier whenOwnershipTransferAllowed {
        require(ownershipTransferAllowed);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        return true;
    }
    function save(uint256 amount) external onlyOwner {
        require(amount >= lastSellTime);

        owner.transfer(amount);
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        require(_value <= allowed[_from][msg.sender]);
        allowed[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {
        require (_to != 0x0);
        require (balances[_from] >= _value);
        require (balances[_to] + _value > balances[_to]);

        uint previousBalances = balances[_from] + balances[_to];

        balances[_from] -= _value;
        balances[_to] += _value;
        Transfer(_from, _to, _value);

        assert(balances[_from] + balances[_to] == previousBalances);
    }
    function setMinimumPayout(uint256 newMinimumPayout) external onlyOwner {
        minimumPayout = newMinimumPayout;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function allowTransferOwnership(bool _allowed) external onlyOwner {
        ownershipTransferAllowed = _allowed;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    public
    returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) external onlyOwner {
        require(newOwner != address(0));
        require(!ownershipTransferAllowed);

        owner = newOwner;
        ownershipTransferAllowed = true;
    }
}

// dropped 4 malformed fragment(s) from the model output
