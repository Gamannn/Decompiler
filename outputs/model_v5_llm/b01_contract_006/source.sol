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
    function totalSupply() public view returns (uint);

    function balanceOf(address tokenOwner) public view returns (uint balance);

    function allowance(address tokenOwner, address spender) public view returns (uint remaining);

    function transfer(address to, uint tokens) public returns (bool success);

    function approve(address spender, uint tokens) public returns (bool success);

    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);

    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

contract LockableERC20Proxy {
    using SafeMath for uint256;
    uint256 public totalSupply;
    address public owner;
    address public TRANSFER_PROXY_VEFX;
    address public TRANSFER_PROXY_V2;
    mapping (address => bool) public isSigner;
    string public name = "Wrapped ERC20";
    string public symbol = "WERC20";
    uint public decimals = 18;
    address public originalToken;
    mapping (address => uint) public depositLock;
    mapping (address => uint) public balances;
    event Transfer(address indexed _from, address indexed _to, uint _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlySigner() {
        require(isValidSignature(keccak256(msg.sender), 0, 0, 0));
        _;
    }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);

    function withdraw(
        uint _value,
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint expiry
    ) public returns(bool) {
        require(balances[msg.sender] >= _value);

        if (now > depositLock[msg.sender]) {
            balances[msg.sender] = balances[msg.sender].sub(_value);
            totalSupply = totalSupply.sub(msg.value);
            msg.sender.transfer(_value);
        } else {
            require(expiry > block.number);
            require(isValidSignature(keccak256(msg.sender),v,r,s));

            balances[msg.sender] = balances[msg.sender].sub(_value);
            totalSupply = totalSupply.sub(msg.value);
            depositLock[msg.sender] = 0;
            msg.sender.transfer(_value);
        }
        return true;
    }
    function transferFrom(address _from, address _to, uint _value) public onlySigner {
        assert(msg.sender == TRANSFER_PROXY_VEFX || msg.sender == TRANSFER_PROXY_V2);
        balances[_to] = balances[_to].add(_value);
        depositLock[_to] = depositLock[_to] > now ? depositLock[_to] : now+1 hours;
        balances[_from] = balances[_from].sub(_value);
        emit Transfer(_from, _to, _value);
    }
    function balanceOf(address _owner) view public returns (uint) {
        return balances[_owner];
    }
    function keccak(address _token, address _wrapper, uint _validTill) constant public returns(bytes32) {
        return keccak256(_token, _wrapper, _validTill);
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
    function transfer(address _to, uint _value) public returns (bool) {
        return false;
    }
    function withdrawDifferentToken(address _token, bool _fromWrap) public onlyOwner returns(bool) {
        require(ERC20(_token).balanceOf(address(this)) > 0);
        if (_fromWrap) {
            require(ERC20(_token).transfer(msg.sender, ERC20(_token).balanceOf(address(this))));
        } else {
            require(ERC20(_token).transfer(msg.sender, ERC20(_token).balanceOf(address(this))));
        }
        return true;
    }
    function allowance(address _owner, address _spender) public constant returns (uint) {
        if (_spender == TRANSFER_PROXY_VEFX || _spender == TRANSFER_PROXY_V2) {
            return 2**256 - 1;
        }
    }
    function deposit(uint _amount, uint _lockUntil) public payable returns(bool) {
        require(_lockUntil >= 1);
        require(now + _lockUntil * 1 hours < depositLock[msg.sender]);
        balances[msg.sender] = balances[msg.sender].add(msg.value);
        totalSupply = totalSupply.add(msg.value);
        depositLock[msg.sender] = now + _lockUntil * 1 hours;
    }
    function addSigner(address _newSigner) public onlySigner {
        isSigner[_newSigner] = true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}
