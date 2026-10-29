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

interface ERC20Interface {
    function transfer(address to, uint tokens) external;
    function balanceOf(address tokenOwner) external view returns (uint balance);
}

contract ERC20 {
    event OwnershipTransferred(address owner, address newOwner);
    using SafeMath for uint256;
    uint256 public totalSupply;
    address public owner;
    mapping(address => uint256) balances;
    mapping(address => mapping (address => uint256)) allowed;
    mapping(address => bool) signers;
    string public name;
    string public symbol;
    uint256 public decimals;
    address public TRANSFER_PROXY;
    address public originalToken;
    mapping(address => uint256) public depositLock;
    mapping(address => uint256) public balances;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlySigner() {
        require(signers[msg.sender]);
        _;
    }

    function transferFrom(address _from, address _to, uint256 _value) external {
        require(msg.sender == TRANSFER_PROXY);

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        emit Transfer(_from, _to, _value);
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function keccak(address _from, address _to, uint256 _value) view public returns (bytes32) {
        return keccak256(_from, _to, _value);
    }
    function isValidSignature(
        bytes32 hash,
        uint8 v,
        bytes32 r,
        bytes32 s)
    public view returns(bool) {
        return signers[ecrecover(keccak256("\x19Ethereum Signed Message:\n32", hash),v,r,s)];
    }
    function withdraw(
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint256 amount,
        uint256 nonce
    ) external returns(bool) {
        require(balanceOf(msg.sender) >= amount);

        if (now > depositLock[msg.sender]) {
            balances[msg.sender] = balances[msg.sender].sub(amount);
            msg.sender.transfer(amount);
        } else {
            require(block.number < nonce);
            require(isValidSignature(keccak256(this, address(this), nonce), v, r, s));
            balances[msg.sender] = balances[msg.sender].sub(amount);
            msg.sender.transfer(amount);
        }
        return true;
    }
    function transfer(address _to, uint256 _value) external returns (bool success) {
        return false;
    }
    function withdrawDifferentToken(address _tokenAddress, bool _toCaller) public onlyOwner returns(bool success){
        require(ERC20Interface(_tokenAddress).balanceOf(address(this)) > 0);

        if (_toCaller) {
            ERC20Interface(_tokenAddress).transfer(msg.sender, ERC20Interface(_tokenAddress).balanceOf(address(this)));
        } else {
            ERC20Interface(_tokenAddress).transfer(address(this), ERC20Interface(_tokenAddress).balanceOf(address(this)));
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        if (_spender == originalToken) {
            return 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF;
        } else {
            return 0;
        }
    }
    function deposit(uint256 _value, uint256 _lockTime) external payable returns(bool success) {
        require(_lockTime >= 1);
        require(now.add(_lockTime * 1 hours) >= depositLock[msg.sender]);

        balances[msg.sender] = balances[msg.sender].add(msg.value);

        depositLock[msg.sender] = now + _lockTime * 1 hours;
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

