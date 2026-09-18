pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract EtherToken {
    address public owner;
    bool public ownershipTransferAllowed;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 private _initialSupply;
    uint256 private _minimumPayout;
    uint256 private _sellPrice;
    uint256 private _buyPrice;
    uint256 public totalBought;
    uint256 public totalSold;
    uint256 public totalSaved;
    uint256 public totalRestored;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function save(uint256 amount) public onlyOwner {
        require(amount >= _sellPrice);

        owner.transfer(amount);
    }
    function minimumPayout() public constant returns (uint256) {
        return _minimumPayout;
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

        var previousBalances = balanceOf[_from] + balanceOf[_to];

        balanceOf[_from] -= _value;

        balanceOf[_to] += _value;
        Transfer(_from, _to, _value);

        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
    }
    function sellPrice()
    public
    constant
    returns (uint256)
    {
        return _sellPrice;
    }
    function setMinimumPayout(uint256 newMinimumPayout) public onlyOwner {
        _minimumPayout = newMinimumPayout;
    }
    function buyPrice()
    public
    constant
    returns (uint256)
    {
        return _buyPrice;
    }
    function allowTransferOwnership(bool allowed) onlyOwner public {
        ownershipTransferAllowed = allowed;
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
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        require(!ownershipTransferAllowed);

        owner = newOwner;
        ownershipTransferAllowed = false;
    }
}

// dropped 8 malformed fragment(s) from the model output
