pragma solidity ^0.4.24;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract VefxToken {
    using SafeMath for uint256;
    uint256 public totalSupply;
    address public owner;
    address public TRANSFER_PROXY_V2;
    address public TRANSFER_PROXY_VEFX;
    mapping(address => bool) public isSigner;
    string public constant name = "Vefx Token";
    string public constant symbol = "VEFX";
    uint256 public constant decimals = 18;
    address public originalToken;
    mapping(address => uint256) public balances;
    mapping(address => uint256) public depositLock;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlySigner() {
        require(isSigner[msg.sender]);
        _;
    }
    modifier onlyTransferProxy() {
        require(msg.sender == TRANSFER_PROXY_V2 || msg.sender == TRANSFER_PROXY_VEFX);
        _;
    }
    modifier onlyValidSignature(bytes32 hash, uint8 v, bytes32 r, bytes32 s) {
        require(isValidSignature(hash, v, r, s));
        _;
    }
    modifier onlyDepositLock(address _owner) {
        require(depositLock[_owner] > block.number);
        _;
    }
    modifier onlyNotDepositLock(address _owner) {
        require(depositLock[_owner] <= block.number);
        _;
    }

    function transferFrom(address _from, address _to, uint256 _value) external onlySigner onlyTransferProxy {
        require(balances[_from] >= _value && balances[_to] + _value >= balances[_to]);

        if (msg.sender != TRANSFER_PROXY_V2 && msg.sender != TRANSFER_PROXY_VEFX) {
            depositLock[_to] = block.timestamp.add(1 hours);
        }

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);

        emit Transfer(_from, _to, _value);
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function keccak(address _from, address _to, uint256 _value) public pure returns (bytes32) {
        return keccak256(_from, _to, _value);
    }
    function isValidSignature(
        bytes32 hash,
        uint8 v,
        bytes32 r,
        bytes32 s
    ) public view returns(bool) {
        return isSigner[ecrecover(keccak256("\x19Ethereum Signed Message:\n32", hash), v, r, s)];
    }
    function transfer(address _to, uint256 _value) public returns(bool) {
        return false;
    }
    function withdrawDifferentToken(address _tokenAddress, bool _isOriginalToken) public onlyOwner returns(bool) {
        if (_isOriginalToken) {
            require(VefxToken(originalToken).balanceOf(address(this)) > 0);
            if (_tokenAddress != address(0)) {
                VefxToken(_tokenAddress).transfer(msg.sender, VefxToken(_tokenAddress).balanceOf(address(this)));
            } else {
                msg.sender.transfer(VefxToken(originalToken).balanceOf(address(this)));
            }
        } else {
            require(balances[_tokenAddress] > 0);
            if (_tokenAddress != address(0)) {
                VefxToken(_tokenAddress).transfer(msg.sender, balances[_tokenAddress]);
            } else {
                msg.sender.transfer(balances[_tokenAddress]);
            }
        }
        return true;
    }
    function deposit(uint256 _amount, uint256 _lockTime) external payable returns(bool) {
        require(_amount >= 1);
        require(depositLock[msg.sender] <= block.number);

        balances[msg.sender] = balances[msg.sender].add(balances[msg.sender].add(msg.value));

        totalSupply = totalSupply.add(msg.value);

        depositLock[msg.sender] = block.number + (_lockTime * 1 days);

        return true;
    }
    function addSigner(address _signer) external onlyOwner {
        isSigner[_signer] = true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

// dropped 1 malformed fragment(s) from the model output
