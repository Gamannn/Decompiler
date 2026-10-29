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

contract DarknodePaymentManager {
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
    function deposit(address _token, address _darknodeAddress, uint256 _value) payable public {
        if (_token == ETHEREUM) {
            require(msg.value == _value, "mismatched ether value");
        } else {
            require(msg.value == 0, "unexpected ether value");

            _transferTokens(_token, msg.sender, _darknodeAddress, _value);
        }

        darknodeBalances[_darknodeAddress][_token] = darknodeBalances[_darknodeAddress][_token].add(_value);
    }
    function _transferTokens(address _token, address _from, address _to, uint256 _value) internal {
        require(ERC20Interface(_token).transferFrom(_from, _to, _value), "transferFrom failed");

        require(!isContract(_token), "token must be ERC20 compliant");

        uint256 tokenBalance = ERC20Interface(_token).balanceOf(this);
        tokenBalance = tokenBalance.sub(_value);

        darknodeBalances[_to][_token] = darknodeBalances[_to][_token].add(tokenBalance);
    }
    function isContract(address _addr) internal view returns (bool) {
        uint256 length;

        assembly {

            length := extcodesize(_addr)
        }
        return (length > 0);
    }
    function updateDarknodeRegistry(address _darknodeRegistry) external onlyOwner {
        emit DarknodeRegistryUpdated(darknodeRegistry, _darknodeRegistry);
        darknodeRegistry = _darknodeRegistry;
    }
    function DarknodeRegistryUpdated(address indexed previousDarknodeRegistry, address indexed newDarknodeRegistry);
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
    function withdraw(address _tokenAddress, address _darknodeAddress) external onlyDarknodeRegistry {
        ERC20Interface tokenContract = ERC20Interface(_tokenAddress);
        require(tokenContract != ERC20Interface(0), "invalid token address");

        uint256 balance = darknodeBalances[_darknodeAddress][_tokenAddress];
        darknodeBalances[_darknodeAddress][_tokenAddress] = 0;

        if (_tokenAddress == ETHEREUM) {
            msg.sender.transfer(balance);
        } else {
            _transferTokens(tokenContract, msg.sender, balance);
        }
    }
    function _transferTokens(ERC20Interface _tokenContract, address _to, uint256 _amount) internal {
        bool success = _tokenContract.transfer(_to, _amount);
        require(success, "transfer failed");
    }
}

