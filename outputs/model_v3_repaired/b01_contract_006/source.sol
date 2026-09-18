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

contract VeFXVault {
    using SafeMath for uint256;
    uint256 constant MAX_UINT256 = 2**256 - 1;
    address private _owner;
    uint256 public totalSupply;
    address public owner;
    address public TRANSFER_PROXY_VEFX;
    address public TRANSFER_PROXY_V2;
    mapping (address => bool) public isSigner;
    string public name;
    string public symbol;
    uint256 public decimals;
    address public originalToken;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public depositLock;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlySigner() {
      require(isSigner[msg.sender]);
      _;
    }

    function transferFrom(address from, address to, uint256 value) external onlySigner {
      require((msg.sender == TRANSFER_PROXY_VEFX) || (msg.sender == TRANSFER_PROXY_V2));
      balances[to] = balances[to].add(value);
      depositLock[from] = now < depositLock[from] ? now + 1 hours : depositLock[from] + 1 hours;
      balances[from] = balances[from].sub(value);

      emit Transfer(from, to, value);
    }
    function balances(address _owner) public view returns (uint256) {
      return balances[_owner];
    }
    function balanceOf(address who) public view returns (uint256) {
      return balances[who];
    }
    function keccak(address _from, address _to, uint256 _amount) public view returns(bytes32) {
      return keccak256(_from, _to, _amount);
    }
    function isSigner(address signer) public view returns(bool) {
      return isSigner[signer];
    }
    function isValidSignature(
      bytes32 hash,
      uint8 v,
      bytes32 r,
      bytes32 s)
      public
      view
      returns (bool)
    {
      return isSigner[ecrecover(
        keccak256("\x19Ethereum Signed Message:\n32", hash),
        v,
        r,
        s
      )];
    }
    function transfer(address , uint256 ) public pure returns(bool) {
      return false;
    }
    function depositLock(address _addr) public view returns (uint256) {
      return depositLock[_addr];
    }
    function allowance(address _owner, address _spender)
      public view returns (uint256 remaining) {
      if (_spender == TRANSFER_PROXY_VEFX || _spender == TRANSFER_PROXY_V2) {
        return MAX_UINT256;
      } else {
        return 0;
      }
    }
    function deposit(uint256 _amount, uint256 _lockTime) external payable returns(bool success) {
      require(_lockTime >= 1 days);

      require(now.add(_lockTime.mul(1 hours)) >= depositLock[msg.sender]);

      balances[msg.sender] = balances[msg.sender].add(msg.value);
      totalSupply = totalSupply.add(msg.value);
      depositLock[msg.sender] = now.add(_lockTime.mul(1 hours));
    }
    function addSigner(address signer) external onlySigner {
      isSigner[signer] = true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(_owner, newOwner);
      _owner = newOwner;
    }
}

// dropped 2 malformed fragment(s) from the model output
