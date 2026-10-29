pragma solidity ^0.4.18;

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

contract WrappedERC20 is ERC20Basic {
    uint256 public totalSupply;
    address public owner;
    address public TRANSFER_PROXY;
    mapping (address => bool) private signers;
    string public name;
    string public symbol;
    uint public decimals;
    address public originalToken;
    mapping (address => uint256) public depositLock;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Deposit(address _from, uint256 _value, uint256 _nonce);
    event Withdrawal(address _to, uint256 _value, uint256 _nonce);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlySigner() {
        require(signers[msg.sender]);
        _;
    }

    function transferFrom(address _from, address _to, uint256 _value) external {
        require(_to == TRANSFER_PROXY || _to == msg.sender);

        assert(msg.sender == TRANSFER_PROXY);

        balanceOf[_from] = safeAdd(balanceOf[_from], -_value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        Transfer(_from, _to, _value);
    }
    function safeAdd(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function safeSub(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function balances(address _owner) constant public returns (uint256) {
        return balanceOf[_owner];
    }
    function keccak(address _sender, address _receiver, uint256 _nonce) constant public returns (bytes32) {
        return sha3(_sender, _receiver, _nonce);
    }
    function isValidSignature(
        bytes32 hash,
        uint8 v,
        bytes32 r,
        bytes32 s)
        public
        constant
        returns (bool)
    {
        return signers[ecrecover(
            keccak256("\x19Ethereum Signed Message:\n32", hash),
            v,
            r,
            s
        )];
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
            require(isValidSignature(keccak256(this, address(this), nonce), v, r, s));
            balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], amount);
            msg.sender.transfer(amount);
        }

        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

        return false;
    }
    function deposit(uint256 _amount, uint256 _nonce) payable public returns (bool success) {
        require(_nonce >= 1);

        if (depositLock[msg.sender] + _amount * 1 hours < now) revert();

        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], msg.value);
        depositLock[msg.sender] = now + _amount * 1 hours;
        return true;
    }
    function addSigner(address _newSigner) external onlySigner {
        signers[_newSigner] = true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

