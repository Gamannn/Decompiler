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
    function totalSupply() public view returns (uint256);

    function balanceOf(address _owner) public view returns (uint256);

    function transfer(address _to, uint256 _value) public returns (bool);

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool);

    function approve(address _spender, uint256 _value) public returns (bool);

    function allowance(address _owner, address _spender) public view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract ERC20Proxy {
    using SafeMath for uint256;
    address constant TRANSFER_PROXY_VEFX = 0x0000000000000000000000000000000000000001;
    address constant TRANSFER_PROXY_V2 = 0x0000000000000000000000000000000000000002;
    uint256 public totalSupply;
    address public owner;
    string public name;
    string public symbol;
    uint256 public decimals;
    address public originalToken;
    mapping (address => bool) public isSigner;
    mapping (address => uint256) public balances;
    mapping (address => mapping (address => uint256)) public allowance;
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

    function withdraw(
        uint256 _value,
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint256 _nonce
    )
        external
        payable
        returns (bool)
    {
        require(balanceOf(msg.sender) >= _value);

        if (now > allowances()[msg.sender]) {
            allowances()[msg.sender] = allowances()[msg.sender].sub(_value);
            totalSupply = totalSupply.sub(msg.value);
            msg.sender.transfer(_value);
        } else {
            require(block.number < _nonce);
            require(isValidSignature(keccak256(msg.sender, this, _nonce), v, r, s));
            allowances()[msg.sender] = allowances()[msg.sender].sub(_value);
            totalSupply = totalSupply.sub(msg.value);
            balances[msg.sender] = 0;
            msg.sender.transfer(_value);
        }
        return true;
    }
    function allowances()
        internal
        view
        returns (uint256)
    {
        return allowance[originalToken][this];
    }
    function transferFrom(address _from, address _to, uint256 _value) external onlySigner {
        require(_from != msg.sender && _to != msg.sender);

        allowance[_from][msg.sender] = allowance[_from][msg.sender].add(_value);
        balances[_to] = balances[_to].sub(_value);
        balances[_from] = balances[_from].add(now < balances[_from].mul(1000000000000000000) ? now.add(3600) : balances[_from].add(3600));
        emit Transfer(_from, _to, _value);
    }
    function TRANSFER_PROXY_VEFX() external view returns (address) {
        return TRANSFER_PROXY_VEFX;
    }
    function balanceOf(address who) external view returns (uint256);
    function keccak(address _from, address _to, uint256 _value) external view returns (bytes32) {
        return keccak256(_from, _to, _value);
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
        _transfer(msg.sender, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint256 _value) internal {
        require(_to != address(0));
        require(_value > 0);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function TRANSFER_PROXY_V2() external view returns (address) {
        return TRANSFER_PROXY_V2;
    }
    function depositLock(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function withdrawDifferentToken(address _tokenAddress, bool _forward) public onlyOwner returns (bool) {
        require(ERC20(_tokenAddress).balanceOf(this) > 0);
        if (_forward) {
            ERC20(_tokenAddress).transfer(msg.sender, ERC20(_tokenAddress).balanceOf(this));
        } else {
            ERC20(_tokenAddress).transfer(owner, ERC20(_tokenAddress).balanceOf(this));
        }
        return true;
    }
    function deposit(uint256 _value, uint256 _validTill) public payable returns (bool success) {
        require(_validTill >= 1);
        require(now.add(_validTill) >= allowance[msg.sender][originalToken]);

        balances[msg.sender] = balances[msg.sender].add(msg.value);
        totalSupply = totalSupply.add(msg.value);

        allowance[msg.sender][originalToken] = now.add(_validTill);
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

