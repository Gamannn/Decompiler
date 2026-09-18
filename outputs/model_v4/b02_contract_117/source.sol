pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract EtherToken {
    address public owner;
    bool public ownershipTransferAllowed = false;
    string public name = "Ether Token";
    string public symbol = "ETH";
    uint8 public decimals = 18;
    uint256 _totalSupply = 0;
    uint256 public minimumPayout = 1 finney;
    uint256 public constant MAX_UINT256 = 2**256 - 1;
    uint256 public sellPrice = 1;
    uint256 public buyPrice = 1;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier canTransferOwnership() {
        require(ownershipTransferAllowed);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function totalSupply() public constant returns (uint256 totalSupply) { totalSupply; }
    function save(uint256 amount) external onlyOwner {
        require(amount >= minimumPayout);

        owner.transfer(amount);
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
        Transfer(_from, _to, _value);

        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
    }
    function setMinimumPayout(uint256 newMinimumPayout) onlyOwner public {
        minimumPayout = newMinimumPayout;
    }
    function allowTransferOwnership(bool allowed) public onlyOwner {
        ownershipTransferAllowed = allowed;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    public returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);

        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function transferOwnership(address newOwner) public onlyOwner canTransferOwnership {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        ownershipTransferAllowed = false;
    }
}

// dropped 7 malformed fragment(s) from the model output
