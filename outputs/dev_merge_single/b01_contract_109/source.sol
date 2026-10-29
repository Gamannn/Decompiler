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

interface ERC20Interface {
    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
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

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(
      address indexed owner,
      address indexed spender,
      uint256 value
    );
}

contract DarknodePayment {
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
    event DarknodeRegistryUpdated(address indexed oldDarknodeRegistry, address indexed newDarknodeRegistry);

    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function deposit(address _token, address _darknodeId, uint _value) payable public {
        if (_token == ETHEREUM) {
            require(msg.value == _value, "mismatched ether value");
        } else {
            require(msg.value == 0, "unexpected ether value");

            ERC20Interface(_token).transferFrom(msg.sender, this, _value);
        }

        darknodeBalances[_darknodeId][_token] = darknodeBalances[_darknodeId][_token].add(_value);
    }
    function updateDarknodeRegistry(address _darknodeRegistry) external onlyOwner {
        emit DarknodeRegistryUpdated(darknodeRegistry, _darknodeRegistry);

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
    function withdraw(address _tokenAddress, address _darknodeAddress) public onlyDarknodeRegistry {
        ERC20 tokenContract = ERC20(_tokenAddress);
        require(tokenContract != ERC20(0), "invalid token address");

        uint amount = darknodeBalances[_darknodeAddress][_tokenAddress];
        darknodeBalances[_darknodeAddress][_tokenAddress] = 0;

        if (_tokenAddress == ETHEREUM) {
            msg.sender.transfer(amount);
        } else {
            _transferTokens(tokenContract, msg.sender, amount);
        }
    }
    function _transferTokens(ERC20 _tokenContract, address _to, uint _amount) internal {
        bool success = false;
        success = _tokenContract.transfer(_to, _amount);
        require(success, "transfer failed");
    }
}

