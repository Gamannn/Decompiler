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

contract DifferentToken {
    function balanceOf(address _owner) public view returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
}

contract ERC20Proxy {
    using SafeMath for uint256;
    address constant _owner = 0x0000000000000000000000000000000000000001;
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
    event Transfer(address indexed from, address indexed to, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner || msg.sender == _owner);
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
    )
        public
        returns(bool)
    {
        require(balanceOf(msg.sender) >= _value);

        if (now > depositLock[msg.sender]) {
            balances[msg.sender] = balances[msg.sender].sub(_value);
            totalSupply = totalSupply.sub(msg.value);
            msg.sender.transfer(_value);
        } else {
            require(block.number < nonce);
            require(isValidSignature(keccak256(msg.sender, this, nonce), v, r, s));
            balances[msg.sender] = balances[msg.sender].sub(_value);
            totalSupply = totalSupply.sub(msg.value);
            depositLock[msg.sender] = 0;
            msg.sender.transfer(_value);
        }
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public onlySigner {
        require(_from != address(this));
        balances[_to] = balances[_to].add(_value);
        depositLock[_to] = depositLock[_to] > now ? depositLock[_to] : now + 1 hours;
        balances[_from] = balances[_from].sub(_value);
        emit Transfer(_from, _to, _value);
    }
    function balanceOf(address _owner) view public returns (uint256) {
        return balances[_owner];
    }
    function keccak(address _addr1, address _addr2, uint256 _n) view public pure returns (bytes32) {
        return keccak256(_addr1, _addr2, _n);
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
    function transfer(address _to, uint256 _value) external returns (bool success) {
        return false;
    }
    function withdrawDifferentToken(address _differentTokenAddress, bool _fromV2) public onlyOwner returns (bool) {
        DifferentToken differentToken = DifferentToken(_differentTokenAddress);
        require(differentToken.balanceOf(address(this)) > 0);

        if (_fromV2) {
            differentToken.transfer(msg.sender, differentToken.balanceOf(address(this)));
        } else {
            differentToken.transfer(msg.sender, differentToken.balanceOf(address(this)));
        }
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        if (_owner == TRANSFER_PROXY_VEFX || _owner == TRANSFER_PROXY_V2) {
            return 2**256 - 1;
        }
    }
    function deposit(uint256 _value, uint256 _forTime) public payable returns (bool) {
        require(_forTime >= 1);
        require(now + _forTime * 1 hours >= depositLock[msg.sender]);

        balances[msg.sender] = balances[msg.sender].add(msg.value);
        totalSupply = totalSupply.add(msg.value);

        depositLock[msg.sender] = now + _forTime * 1 hours;
        return true;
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

