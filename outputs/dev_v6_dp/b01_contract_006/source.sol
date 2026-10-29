pragma solidity ^0.4.24;

interface ERC20 { function balanceOf(address) external view returns (uint256); function transfer(address, uint256) external returns (bool); }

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
    function totalSupply() external constant returns (uint256 supply);

    function balanceOf(address _owner) external constant returns (uint256 balance);

    function transfer(address _to, uint256 _value) external returns (bool success);

    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success);

    function approve(address _spender, uint256 _value) external returns (bool success);

    function allowance(address _owner, address _spender) external constant returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
}

contract ERC20Proxy {
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    using SafeMath for uint256;
    uint256 public totalSupply;
    address public owner;
    address public TRANSFER_PROXY_VEFX;
    address public TRANSFER_PROXY_V2;
    mapping (address => bool) public isSigner;
    string public name;
    string public symbol;
    uint256 public decimals;
    address public originalToken;
    mapping (address => uint256) public depositLock;
    mapping (address => uint256) public balances;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlySigner() {
        require(isSigner[msg.sender]);
        _;
    }

    function withdraw(
        uint256 amount,
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint256 nonce
    )
        public
        returns(bool)
    {
        require(balanceOf(msg.sender) >= amount);

        if (now > depositLock[msg.sender]) {
            balances[msg.sender] = balances[msg.sender].sub(amount);
            totalSupply = totalSupply.sub(msg.value);
            msg.sender.transfer(amount);
        } else {
            require(block.number < nonce);
            require(isValidSignature(keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", this, msg.sender, address(this), nonce)),v,r,s));
            balances[msg.sender] = balances[msg.sender].sub(amount);
            totalSupply = totalSupply.sub(msg.value);
            depositLock[msg.sender] = 0;
            msg.sender.transfer(amount);
        }
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) external onlySigner {
        require(_from != msg.sender && _to != msg.sender);

        balances[_to] = balances[_to].add(_value);
        if (now < depositLock[_to]) {
            depositLock[_to] = now.add(1 hours);
        } else {
            depositLock[_to] = now.add(1 hours);
        }
        balances[_from] = balances[_from].sub(_value);
        emit Transfer(_from, _to, _value);
    }
    function balanceOf(address who) public view returns (uint256) {
        return balances[who];
    }
    function keccak(address _from, address _to, uint256 _value) view public returns (bytes32) {
        return keccak256(_from, _to, _value);
    }
    function isValidSignature(
        bytes32 hash,
        uint8 v,
        bytes32 r,
        bytes32 s)
    public view returns (bool) {
        return isSigner[ecrecover(keccak256("\x19Ethereum Signed Message:\n32", hash),v,r,s)];
    }
    function transfer(address _to, uint256 _value) external returns (bool success) {
        return false;
    }
    function withdrawDifferentToken(address _tokenAddress, bool _toContract) public onlyOwner returns(bool){
        require(ERC20(_tokenAddress).balanceOf(this) > 0);

        if (_toContract) {
            ERC20(_tokenAddress).transfer(owner, ERC20(_tokenAddress).balanceOf(this));
        } else {
            ERC20(_tokenAddress).transfer(msg.sender, ERC20(_tokenAddress).balanceOf(this));
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        if (_spender == TRANSFER_PROXY_VEFX || _spender == TRANSFER_PROXY_V2) {
            return 2**256 - 1;
        } else {
            return 0;
        }
    }
    function deposit(uint256 _value, uint256 _lockTime) external payable returns (bool success) {
        require(_lockTime >= 1);
        require(now.add(_lockTime * 1 hours) >= depositLock[msg.sender]);

        balances[msg.sender] = balances[msg.sender].add(msg.value);

        totalSupply = totalSupply.add(msg.value);

        depositLock[msg.sender] = now.add(_lockTime * 1 hours);
    }
    function addSigner(address _newSigner) external onlySigner {
        isSigner[_newSigner] = true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

