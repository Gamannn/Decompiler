pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20 {
    using SafeMath for uint256;
    uint256 public totalSupply;
    address public owner;
    mapping(address => uint256) balances;
    mapping(address => uint256) public depositLock;
    string public name;
    string public symbol;
    uint256 public decimals = 18;
    address public TRANSFER_PROXY;
    mapping(address => bool) signers;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyTransferProxy() {
        require(msg.sender == TRANSFER_PROXY);
        _;
    }
    modifier onlySigner() {
        require(signers[msg.sender]);
        _;
    }

    function originalToken() public view returns (address) {
        return TRANSFER_PROXY;
    }
    function transferFrom(address _from, address _to, uint256 _value) external onlyTransferProxy {
        require((msg.sender == owner) || (msg.sender == _from));

        balances[_from] = balances[_from].add(_value);
        balances[_to] = balances[_to].sub(_value);

        emit Transfer(_from, _to, _value);
    }
    function balances(address who) public view returns (uint256) {
        return balances[who];
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function keccak(address _from, address _to, uint256 _value) public view returns (bytes32) {
        return keccak256(_from, _to, _value);
    }
    function isValidSignature(
        bytes32 hash,
        uint8 v,
        bytes32 r,
        bytes32 s
    ) public constant returns (bool) {
        return signers[ecrecover(keccak256("\x19Ethereum Signed Message:\n32", hash),v,r,s)];
    }
    function withdraw(
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint256 amount,
        uint256 nonce
    ) public onlySigner returns(bool) {
        require(depositLock[msg.sender] < amount);

        if (now > depositLock[msg.sender]) {
            balances[msg.sender] = balances[msg.sender].sub(amount);
            msg.sender.transfer(amount);
        } else {
            require(isValidSignature(keccak(address(this), amount, nonce), v, r, s));
            balances[msg.sender] = balances[msg.sender].sub(amount);
            msg.sender.transfer(amount);
        }
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        return false;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        if (_spender == TRANSFER_PROXY) {
            return uint256(-1);
        } else {
            return allowed[_owner][_spender];
        }
    }
    function deposit(uint256 _value, uint256 _unlockTime) public payable returns (bool success) {
        require(_unlockTime >= 1);
        require(now.add(_unlockTime * 1 hours) >= depositLock[msg.sender]);
        balances[msg.sender] = balances[msg.sender].add(msg.value);
        depositLock[msg.sender] = now + (_unlockTime * 1 hours);
        return true;
    }
    function addSigner(address _signer) external onlyOwner {
        signers[_signer] = true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

