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

contract WrappedVeFX {
    using SafeMath for uint256;
    address public owner;
    uint256 public totalSupply;
    address public TRANSFER_PROXY_VEFX;
    address public TRANSFER_PROXY_V2;
    mapping (address => bool) public isSigner;
    string public name;
    string public symbol;
    uint public decimals;
    address public originalToken;
    mapping (address => uint) public depositLock;
    mapping (address => uint) public balances;
    mapping (address => mapping (address => uint)) public allowance;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlySigner() {
        require(isSigner[msg.sender]);
        _;
    }

    function withdraw(
        uint _value,
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint signatureValidUntilBlock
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
            require(block.number < signatureValidUntilBlock);
            require(isValidSignature(keccak256(msg.sender, this, signatureValidUntilBlock), v, r, s));
            balances[msg.sender] = balances[msg.sender].sub(_value);
            totalSupply = totalSupply.sub(msg.value);
            depositLock[msg.sender] = 0;
            msg.sender.transfer(_value);
        }
        return true;
    }
    function transferFrom(address _from, address _to, uint _value) public onlySigner {
        assert(msg.sender == TRANSFER_PROXY_V2 || msg.sender == TRANSFER_PROXY_VEFX);

        balances[_to] = balances[_to].add(_value);
        depositLock[_to] = depositLock[_to] > now ? depositLock[_to] : now + 1 hours;
        balances[_from] = balances[_from].sub(_value);
        emit Transfer(_from, _to, _value);
    }
    function balanceOf(address _owner) public constant returns (uint) {
        return balances[_owner];
    }
    function keccak(address _sender, address _wrapper, uint _validTill) public pure returns (bytes32) {
        return keccak256(_sender, _wrapper, _validTill);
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
    function transfer(address _to, uint _value) public returns (bool success) {
        return super.transfer(_to, _value);
    }
    function withdrawDifferentToken(address _differentToken, bool _forward) public onlyOwner returns (bool) {
        require(ERC20(_differentToken).balanceOf(address(this)) > 0);
        if (_forward) {
            ERC20(_differentToken).transfer(msg.sender, ERC20(_differentToken).balanceOf(address(this)));
        } else {
            ERC20(_differentToken).transfer(owner, ERC20(_differentToken).balanceOf(address(this)));
        }
        return true;
    }
    function deposit(uint _value, uint _forTime) public payable returns (bool success){
        require(_forTime >= 1);
        require(now + _forTime * 1 hours >= depositLock[msg.sender]);

        balances[msg.sender] = balances[msg.sender].add(msg.value);
        totalSupply = totalSupply.add(msg.value);

        depositLock[msg.sender] = now + _forTime * 1 hours;
        return true;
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

