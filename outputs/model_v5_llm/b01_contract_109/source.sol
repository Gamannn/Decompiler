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

interface ERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender)
    external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value)
    external returns (bool);

    function transferFrom(address from, address to, uint256 value)
    external returns (bool);

    event Transfer(
      address indexed from,
      address indexed to,
      uint256 value
    );

    event Approval(
      address indexed owner,
      address indexed spender,
      uint256 value
    );
}

contract DarknodePaymentStore {
    using SafeMath for uint256;
    address public owner;
    string public VERSION;
    address constant public ETHEREUM = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    address public darknodeRegistry;
    mapping (address => mapping (address => uint256)) public darknodeBalances;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function deposit(address _token, address _darknode, uint256 _value) payable public {
        if (_token == ETHEREUM) {
            require(msg.value == _value, "mismatch ether value");
        } else {
            require(msg.value == 0, "unexpected ether value");

            require(ERC20(_token).transferFrom(msg.sender, this, _value),
              "transferFrom failed");
        }

        darknodeBalances[_darknode][_token] = darknodeBalances[_darknode][_token].add(_value);
    }
    function updateDarknodeRegistry(address _darknodeRegistry) external onlyOwner {
        emit OwnershipTransferred(darknodeRegistry, _darknodeRegistry);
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
    function withdraw(address _token, address _darknode) public {
        require(darknodeRegistry != address(0), "invalid darknode owner");

        address darknodeWallet = DarknodeInterface(darknodeRegistry).getDarknodeWallet(_darknode);
        require(darknodeWallet != address(0), "invalid darknode owner");

        uint256 amount = darknodeBalances[_token][_darknode];
        darknodeBalances[_token][_darknode] = 0;

        if (_token == ETHEREUM) {
            _darknode.transfer(amount);
        } else {
            ERC20(_token).transfer(_darknode, amount);
        }
    }
}
