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

contract VeFXStableCoin {
    using SafeMath for uint256;
    uint256 public totalSupply;
    address public owner;
    address public TRANSFER_PROXY_VEFX;
    address public TRANSFER_PROXY_V2;
    mapping (address => bool) public isSigner;
    string public name = "VeFX Stable Coin";
    string public symbol = "VEFX";
    uint256 public decimals = 18;
    address public originalToken;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public depositLock;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyTransferProxy() {
        require(msg.sender == TRANSFER_PROXY_VEFX || msg.sender == TRANSFER_PROXY_V2);
        _;
    }

    function transferFrom(address _from, address _to, uint256 _value) public onlySigner {
        require(now < depositLock[_from]);
        depositLock[_from] = now + 1 hours;
        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);

        emit Transfer(_from, _to, _value);
    }
    function onlySigner() view internal {
        require(isSigner[msg.sender] || isSigner[TRANSFER_PROXY_VEFX] || isSigner[TRANSFER_PROXY_V2]);
    }
    function balanceOf(address _owner) view public returns (uint256) {
        return balances[_owner];
    }
    function keccak(address _addr1, address _addr2, uint256 _amount) public pure returns (bytes32) {
        return keccak256(_addr1, _addr2, _amount);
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
        return isSigner[ecrecover(
            keccak256("\x19Ethereum Signed Message:\n32", hash),
            v,
            r,
            s
        )];
    }
    function transfer(address _to, uint256 _amount) public returns (bool success) {
        return false;
    }
    function deposit(uint256 _amount, uint256 _depositTime) payable public returns(bool) {
        require(_depositTime >= 1);
        require(now.add(_depositTime*1 hours) >= depositLock[msg.sender]);
        balances[msg.sender] = balances[msg.sender].add(msg.value);
        totalSupply = totalSupply.add(msg.value);
        depositLock[msg.sender] = now + _depositTime*1 hours;
        return true;
    }
    function addSigner(address _newSigner) external onlyOwner {
        isSigner[_newSigner] = true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

// dropped 2 malformed fragment(s) from the model output
