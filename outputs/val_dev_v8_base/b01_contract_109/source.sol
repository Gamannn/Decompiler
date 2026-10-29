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

interface TokenERC20 {
  function totalSupply() external view returns (uint256);

  function balanceOf(address who) external view returns (uint256);

  function allowance(address owner, address spender) external view returns (uint256);

  function transfer(address to, uint256 value) external returns (bool);

  function approve(address spender, uint256 value) external returns (bool);

  function transferFrom(address from, address to, uint256 value) external returns (bool);

  event Transfer(address indexed from, address indexed to, uint256 value);

  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract DarknodeRelay {
    using SafeMath for uint256;
    address public owner;
    string public VERSION = "v1";
    address constant public ETHEREUM = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    address public darknodeRegistry;
    mapping (address => mapping (address => uint)) public darknodeBalances;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyDarknodeRegistry() {
      require(msg.sender == darknodeRegistry);
      _;
    }

    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function deposit(address _token, address _darknode, uint _value) payable public {
      if (_token == ETHEREUM) {
        require(msg.value == _value, "mismatched ether value");
      } else {
        require(msg.value == 0, "unexpected ether value");
        _value = ERC20(_token).transferFrom(msg.sender, this, _value);
      }

      darknodeBalances[_darknode][_token] = darknodeBalances[_darknode][_token].add(_value);
    }
    function updateDarknodeRegistry(address _darknodeRegistry) external onlyOwner {
      emit DarknodeRegistryUpdate(darknodeRegistry, _darknodeRegistry);

      darknodeRegistry = _darknodeRegistry;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
    function withdraw(address _token, address _darknodeAddress) public onlyDarknodeRegistry {
      TokenERC20 token = TokenERC20(_token);
      address owner = darknodeBalances[_darknodeAddress][_token];
      require(owner != address(0), "invalid darknode owner");

      uint amount = darknodeBalances[_darknodeAddress][_token];
      delete darknodeBalances[_darknodeAddress][_token];

      if (_token == ETHEREUM) {
        owner.transfer(amount);
      } else {
        transferTokens(token, owner, amount);
      }
    }
    function transferTokens(TokenERC20 _tokenContract, address _to, uint _amount) private {
      bool success = false;

      if (!_tokenContract.transfer(_to, _amount)) {
        revert("transfer failed");
      }
    }
}

