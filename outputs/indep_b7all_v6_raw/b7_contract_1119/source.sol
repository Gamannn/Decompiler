pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract McFlyToken {
    using SafeMath for uint256;
    mapping(address => uint256) balances;
    uint256 public totalSupply;
    mapping (address => mapping (address => uint256)) internal allowed;
    address public owner;
    address public candidate;
    bool public mintingFinished = false;
    mapping (address => bool) private ownershipRequests;
    string public constant name = "McFlyToken";
    string public constant symbol = "MCFLY";
    uint8 public constant decimals = 18;
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event OwnershipRequested(address indexed _by, address indexed _to);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    event Mint(address indexed to, uint256 amount);
    event MintFinished();
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier canMint() {
        require(!mintingFinished);
        _;
    }
    modifier hasMintPermission() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(mintingFinished || ownershipRequests[msg.sender]);
        return super.transferFrom(_from, _to, _value);
    }
    function mint(address _to, uint256 _amount) onlyOwner canMint public returns (bool) {
        totalSupply = totalSupply.add(_amount);
        balances[_to] = balances[_to].add(_amount);
        Mint(_to, _amount);
        Transfer(0x0, _to, _amount);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function finishMinting() onlyOwner canMint public returns (bool) {
        mintingFinished = true;
        MintFinished();
        return true;
    }
    function requestOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipRequested(owner, newOwner);
        candidate = newOwner;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(ownershipRequests[msg.sender] || msg.sender == owner);

        return super.transfer(_to, _value);
    }
    function allowTransfer(address _owner) external onlyOwner {
        ownershipRequests[_owner] = true;
        OwnershipRequested(_owner, msg.sender);
    }
    function confirmOwnership() public {
        require(candidate == msg.sender);

        OwnershipTransferred(owner, candidate);
        owner = candidate;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
}

