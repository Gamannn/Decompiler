pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract BitCoin {
    using SafeMath for uint256;
    address public owner;
    bool public ownershipTransferAllowed;
    string public constant name = "BitCoin";
    string public constant symbol = "BTC";
    uint8 public constant decimals = 18;
    uint256 public totalSupply;
    uint256 public minimumPayout;
    uint256 public sellPrice;
    uint256 public buyPrice;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier whenOwnershipTransferAllowed() {
        require(ownershipTransferAllowed);
        _;
    }

    function () payable public returns (uint256) {
        uint256 amount = msg.value.mul(sellPrice).div(totalSupply);

        balances[address(this)] = balances[address(this)].sub(amount);

        require(balances[address(this)] * 2 > totalSupply);

        transfer(msg.sender, amount);

        return amount;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        return true;
    }
    function save(uint256 amount) external onlyOwner {
        require(amount < sellPrice);
        owner.transfer(amount);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowed[_from][msg.sender]);
        allowed[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function setMinimumPayout(uint256 newMinimumPayout) external onlyOwner {
        minimumPayout = newMinimumPayout;
    }
    function balanceOf(address tokenOwner) public view returns (uint256 balance) {
        return balances[tokenOwner];
    }
    function allowTransferOwnership(bool _allowance) onlyOwner public {
        ownershipTransferAllowed = _allowance;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) public returns (bool success) {
        if (!approve(_spender, _value)) {
            return false;
        }

        ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _value, this, _extraData);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) external onlyOwner {
        require(newOwner != address(0));
        require(ownershipTransferAllowed);

        owner = newOwner;
        ownershipTransferAllowed = false;
    }
}

// dropped 4 malformed fragment(s) from the model output
