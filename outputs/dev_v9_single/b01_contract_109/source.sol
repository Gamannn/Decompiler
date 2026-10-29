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

interface DarknodeInterface {
    function penalizeNode(address _darknode, uint256 _penaltyAmount) external payable;
    function getPenalty(address _darknode) view external returns (uint256 penalty);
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

contract DarknodePayment {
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
    modifier onlyDarknodeRegistry() {
        require(msg.sender == darknodeRegistry);
        _;
    }

    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function deposit(address _token, address _darknode, uint256 _value) external payable {
        if (_token == ETHEREUM) {
            require(msg.value == _value, "mismatched ether value");
        } else {
            require(msg.value == 0, "unexpected ether value");

            DarknodePayment.deposit(_token, msg.sender, _darknode, _value);
        }

        darknodeBalances[_darknode][_token] = darknodeBalances[_darknode][_token].add(_value);

        DarknodeInterface darknodeContract = DarknodeInterface(darknodeRegistry);
        uint256 penalty = darknodeContract.getPenalty(_darknode).sub(DarknodePayment.penaltyValue(_darknode));
        if (penalty > 0) {
            darknodeBalances[_darknode][_token] = darknodeBalances[_darknode][_token].sub(penalty);
        }
    }
    function updateDarknodeRegistry(address _darknodeRegistry) external onlyOwner {
        emit DarknodeRegistryUpdated(darknodeRegistry, _darknodeRegistry);
        darknodeRegistry = _darknodeRegistry;
    }
    function DarknodeRegistryUpdated(address oldDarknodeRegistry, address newDarknodeRegistry) public;
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
    function withdraw(address _darknode, address _token) public onlyDarknodeRegistry {
        ERC20 __token = ERC20(_token);

        address __darknodeOwner = Darknode(__darknode).owner();

        uint256 __balance = darknodeBalances[__darknode][_token];

        darknodeBalances[__darknode][_token] = 0;

        if (_token == ETHEREUM) {
            __darknodeOwner.transfer(__balance);
        } else {
            __token.transfer(__darknodeOwner, __balance);
            require(!isContract(darknodeRegistry), "transfer failed");
        }
    }
    function isContract(address addr) internal view returns (bool) {
        uint size;

        assembly { size := extcodesize(addr) }
        return size > 0;
    }
}

