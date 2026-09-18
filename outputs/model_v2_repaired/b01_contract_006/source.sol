pragma solidity ^0.4.24;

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

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract TokenERC20 is ERC20 {
    using SafeMath for uint256;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 totalSupply_;
    address owner;
    string public constant name = "VeFX";
    string public constant symbol = "VEFX";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    address public TRANSFER_PROXY_VEFX = 0x0000000000000000000000000000000000000000;
    address public TRANSFER_PROXY_V2 = 0x0000000000000000000000000000000000000000;
    mapping (address => bool) signers;
    ERC20 public originalToken;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public depositLock;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Deposit(address indexed _from, uint256 _value, uint256 _lockTime);
    event Withdrawal(address indexed _to, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlySigner() {
        require(signers[msg.sender]);
        _;
    }

    function transferFrom(address _from, address _to, uint256 _value) external onlySigner {
        require(now < depositLock[_to]);

        balances[_to] = balances[_to].add(_value);

        depositLock[_to] = now + 1 days;

        balances[_from] = balances[_from].sub(_value);

        emit Transfer(_from, _to, _value);
    }
    function balances(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function keccak(address _owner, address _spender, uint256 _amount) public pure returns (bytes32) {
        return keccak256(_owner, _spender, _amount);
    }
    function isSigner(address _signer) public view returns(bool) {
        return signers[_signer];
    }
    function isValidSignature(
        bytes32 hash,
        uint8 v,
        bytes32 r,
        bytes32 s
    ) public view returns (bool) {
        return signers[ecrecover(keccak256("\x19Ethereum Signed Message:\n32", hash),v,r,s)];
    }
    function owner() public view returns (address) {
        return owner;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        return false;
    }
    function depositLock(address _owner) public view returns (uint256) {
        return depositLock[_owner];
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        if (_spender == TRANSFER_PROXY_VEFX || _spender == TRANSFER_PROXY_V2) {
            return uint256(-1);
        } else {
            return 0;
        }
    }
    function deposit(uint256 _amount, uint256 _lockTime) external payable returns (bool) {
        require(_lockTime >= 1);

        require(now.add(_lockTime.mul(1 hours)) > depositLock[msg.sender]);

        balances[msg.sender] = balances[msg.sender].add(msg.value);
        totalSupply = totalSupply.add(msg.value);
        depositLock[msg.sender] = now.add(_lockTime.mul(1 hours));
        return true;
    }
    function addSigner(address _signer) external onlySigner {
        signers[_signer] = true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

// dropped 2 malformed fragment(s) from the model output
