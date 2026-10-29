pragma solidity ^0.4.18;

contract WrappedERC20 {
    event OwnershipTransferred(address owner, address newOwner);
    uint256 public totalSupply;
    address public owner;
    address public TRANSFER_PROXY;
    mapping (address => bool) signers;
    string public name;
    string public symbol;
    uint public decimals;
    address public originalToken;
    mapping (address => uint256) public depositLock;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint)) public allowance;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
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
    function safeAdd(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function safeSub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function balances(address _owner) constant public returns (uint256) {
        return balanceOf[_owner];
    }
    function keccak(address _sender, address _wrapper, uint256 _nonce) view public returns (bytes32) {
        return sha3(_sender, _wrapper, _nonce);
    }
    function isValidSignature(
        bytes32 hash,
        uint8 v,
        bytes32 r,
        bytes32 s)
        public
        constant returns (bool)
    {
        return signers[ecrecover(
            sha3("\x19Ethereum Signed Message:\n32", hash),
            v,
            r,
            s
        )];
    }
    function withdraw(
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint256 amount,
        uint256 nonce
    )
        public
        returns (bool)
    {
        require(balanceOf[msg.sender] >= amount);

        if (now > depositLock[msg.sender]) {

            balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], amount);
            msg.sender.transfer(amount);
        } else {

            require(nonce > block.number);
            require(isValidSignature(keccak256(this, msg.sender, nonce), v, r, s));

            balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], amount);
            msg.sender.transfer(amount);
        }

        return true;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {

        return false;
    }
    function deposit(uint expireTime, uint amount) payable public returns(bool){
        require(expireTime >= 1);
        require(depositLock[msg.sender] < now + expireTime * 1 hours);

        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], msg.value);
        depositLock[msg.sender] = now + expireTime * 1 hours;
        return true;
    }
    function addSigner(address _newSigner) external onlySigner {
        signers[_newSigner] = true;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

