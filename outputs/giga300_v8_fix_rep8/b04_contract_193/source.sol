pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract WrappedERC20 is ERC20Basic {
    using SafeMath for uint256;
    uint256 public totalSupply;
    address public owner;
    address public TRANSFER_PROXY;
    mapping (address => bool) private signers;
    string public name = "Wrapped ERC20 Token";
    string public symbol = "WETH";
    uint public decimals = 18;
    ERC20 public originalToken;
    mapping (address => uint256) public depositLock;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Deposit(address _from, uint256 _value);
    event Withdrawal(address _to, uint256 _value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlySigner() {
      require(signers[msg.sender]);
      _;
    }

    function transferFrom(address _from, address _to, uint256 _value) external {
      assert(msg.sender == TRANSFER_PROXY);

      balanceOf[_to] = balanceOf[_to].add(_value);
      balanceOf[_from] = balanceOf[_from].sub(_value);
      Transfer(_from, _to, _value);
    }
    function balances(address _owner) public constant returns (uint256) {
      return balanceOf[_owner];
    }
    function keccak(address _sender, address _wrapper, uint256 _nonce) public pure returns (bytes32) {
      return keccak256(_sender, _wrapper, _nonce);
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
        return signers[ecrecover(
            keccak256("\x19Ethereum Signed Message:\n32", hash),
            v,
            r,
            s
        )];
    }
    function withdraw(
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint256 nonce,
        uint256 amount
    )
        public
        returns(bool)
    {
        require(balanceOf[msg.sender] >= amount);

        if (now > depositLock[msg.sender]) {
            balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
            msg.sender.transfer(amount);
        } else {
            require(block.number < nonce);
            require(isValidSignature(keccak256(this, msg.sender, nonce), v, r, s));
            balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
            msg.sender.transfer(amount);
        }
        return true;
    }
    function transfer(address _to, uint256 _value) external returns (bool success) {
      _to;
      _value;
      return false;
    }
    function withdrawDifferentToken(ERC20 _differentToken, bool _burn) public onlyOwner returns(bool success){
      require(_differentToken.balanceOf(this) > 0);

      if (_burn) {
        _differentToken.transfer(msg.sender, _differentToken.balanceOf(this));
      } else {
        _differentToken.transfer(owner, _differentToken.balanceOf(this));
      }
    }
    function deposit(uint256 _duration, uint256 _value) payable public returns(bool success){
      require(_duration >= 1);
      require(now + _duration * 1 hours >= depositLock[msg.sender]);

      balanceOf[msg.sender] = balanceOf[msg.sender].add(_value);

      depositLock[msg.sender] = now + _duration * 1 hours;

      return true;
    }
    function addSigner(address _newSigner) external onlySigner {
      signers[_newSigner] = true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}

