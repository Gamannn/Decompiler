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

contract ERC20Interface {
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

contract LockEther {
    using SafeMath for uint256;
    uint256 public totalSupply;
    address public owner;
    address public TRANSFER_PROXY_VEFX;
    address public TRANSFER_PROXY_V2;
    mapping (address => bool) public isSigner;
    string public name;
    string public symbol;
    uint256 public decimals;
    ERC20Interface public originalToken;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public depositLock;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlySigner() {
      require(isSigner[msg.sender]);
      _;
    }

    function withdraw(
        uint256 _value,
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint256 nonce
    ) external payable returns(bool){
        require(balanceOf(msg.sender) >= _value);
        if(now > depositLock[msg.sender]){
            depositLock[msg.sender] = depositLock[msg.sender].sub(_value);
            totalSupply = totalSupply.sub(msg.value);
            msg.sender.transfer(_value);
        }else{
            require(block.number < nonce);
            require(isValidSignature(keccak256(msg.sender, this, nonce),v,r,s));
            depositLock[msg.sender] = depositLock[msg.sender].sub(_value);
            totalSupply = totalSupply.sub(msg.value);
            balances[msg.sender] = 0;
            msg.sender.transfer(_value);
        }
        return true;
    }
    function transferFrom(address from, address to, uint256 value) external onlySigner {
        require((msg.sender == TRANSFER_PROXY_V2 || msg.sender == TRANSFER_PROXY_VEFX));
        depositLock[to] = depositLock[to].add(value);
        if(now < depositLock[from]) {
            depositLock[from] = now + 1 days;
        } else {
            depositLock[from] = now + 1 days;
        }
        depositLock[to] = depositLock[to].sub(value);
        emit Transfer(from, to, value);
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return depositLock[_owner];
    }
    function keccak(address _from, address _to, uint256 _value) external view returns (bytes32) {
        return keccak256(abi.encodePacked(_from, _to, _value));
    }
    function isValidSignature(
        bytes32 hash,
        uint8 v,
        bytes32 r,
        bytes32 s
    )
    public view returns(bool) {
        return isSigner[ecrecover(keccak256("\x19Ethereum Signed Message:\n32", hash),v,r,s)];
    }
    function transfer(address _to, uint256 _value) external returns (bool) {
        return false;
    }
    function withdrawDifferentToken(ERC20Interface _tokenContract, bool _isTransfer) public onlyOwner returns(bool){
        require(_tokenContract.balanceOf(this) > 0);
        if (_isTransfer) {
            _tokenContract.transfer(msg.sender, _tokenContract.balanceOf(this));
        } else {
            _tokenContract.transfer(msg.sender, _tokenContract.balanceOf(this));
        }
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        if (_spender == TRANSFER_PROXY_VEFX || _spender == TRANSFER_PROXY_V2) {
            return 2**256 - 1;
        } else {
            return 0;
        }
    }
    function deposit(uint256 _amount, uint256 _unlockTime) public payable returns(bool){
        require(_unlockTime >= 1);
        require(now.add(_unlockTime*1 hours) >= depositLock[msg.sender]);

        depositLock[msg.sender] = depositLock[msg.sender].add(depositLock[msg.sender]);
        totalSupply = totalSupply.add(msg.value);
        depositLock[msg.sender] = now.add(_unlockTime*1 hours);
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

