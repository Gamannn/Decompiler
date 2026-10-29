pragma solidity ^0.4.18;

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

library ECRecovery {

    function recover(bytes32 hash, uint8 v, bytes32 r, bytes32 s) pure public returns (address) {

        if ((uint256(v) != 27) && (uint256(v) != 28)) {
            return (address(0));
        }

        return ecrecover(hash, v, r, s);
    }

    function toEthSignedMessageHash(bytes32 hash) pure public returns (bytes32) {

        return keccak256("\x19Ethereum Signed Message:\n32", hash);
    }
}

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

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract DepositBox is ERC20Basic {
    uint256 public totalSupply;
    address public owner;
    address public TRANSFER_PROXY;
    mapping (address => bool) private signers;
    string public name;
    string public symbol;
    uint256 public decimals;
    address public originalToken;
    mapping (address => uint256) public depositLock;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Deposit(address _from, uint256 _value, uint256 _fee, uint256 _nonce);
    event Withdrawal(address _to, uint256 _value, uint256 _fee, uint256 _nonce);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlySigner() {
        require(signers[msg.sender]);
        _;
    }

    function transferFrom(address _from, address _to, uint256 _value) external {
        require(TRANSFER_PROXY == _to || TRANSFER_PROXY == _from);

        assert(msg.sender == TRANSFER_PROXY);

        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        Transfer(_from, _to, _value);
    }
    function safeAdd(uint256 x, uint256 y) pure internal returns (uint256 z) {
        if (x > -y) revert();
        return x + y;
    }
    function safeSub(uint256 x, uint256 y) pure internal returns (uint256 z) {
        if (x < y) revert();
        return x - y;
    }
    function balances(address _owner) public view returns (uint256) {
        return balanceOf[_owner];
    }
    function keccak(address _owner, address _spender, uint256 _value) pure external returns (bytes32) {
        return keccak256(_owner, _spender, _value);
    }
    function isValidSignature(
        bytes32 _hash,
        uint8 v,
        bytes32 r,
        bytes32 s
    )
    public view returns (bool)
    {
        address recovered = ECRecovery.recover(ECRecovery.toEthSignedMessageHash(_hash), v, r, s);
        return recovered != address(0) && signers[recovered];
    }
    function withdraw(
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint256 nonce,
        uint256 amount
    ) public returns(bool) {

        require(balanceOf[msg.sender] >= amount);

        if (now > depositLock[msg.sender]) {
            balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], amount);
            msg.sender.transfer(amount);
        } else {
            require(block.number < nonce);
            require(isValidSignature(keccak256(this, msg.sender, nonce), v, r, s));
            balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], amount);
            msg.sender.transfer(amount);
        }

        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        return false;
    }
    function deposit(uint256 _value, uint256 _nonce) external payable returns(bool){
        require(_nonce >= 1);
        require(now + _nonce * 1 hours < depositLock[msg.sender]);

        balanceOf[msg.sender] = SafeMath.add(balanceOf[msg.sender], msg.value);

        depositLock[msg.sender] = now + _nonce * 1 hours;
    }
    function addSigner(address _signer) external onlySigner {
        signers[_signer] = true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

