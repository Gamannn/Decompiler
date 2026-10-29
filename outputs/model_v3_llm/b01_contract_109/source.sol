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

    function balanceOf(address _who) external view returns (uint256);

    function allowance(address _owner, address _spender)
        external view returns (uint256);

    function transfer(address _to, uint256 _value) external returns (bool);

    function approve(address _spender, uint256 _value)
        external returns (bool);

    function transferFrom(address _from, address _to, uint256 _value)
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

contract DarknodeProxy {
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
    function updateDarknodeRegistry(address _darknodeRegistry) external onlyOwner {
        emit OwnershipTransferred(darknodeRegistry, _darknodeRegistry);
        darknodeRegistry = _darknodeRegistry;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function withdraw(address _token, address _darknodeAddress) public {
        require(darknodeRegistry != address(0));
        require(DarknodeInterface(darknodeRegistry).isDarknode(_darknodeAddress));

        uint256 tokenBalance = ERC20Interface(_token).balanceOf(address(this));
        require(tokenBalance > 0, "invalid darknode owner");

        delete darknodeBalances[_token][_darknodeAddress];

        if (_token == ETHEREUM) {
            msg.sender.transfer(tokenBalance);
        } else {
            _transferERC20Tokens(_token, msg.sender, tokenBalance);
        }
    }
    function _transferERC20Tokens(address _token, address _to, uint256 _amount) internal {
        require(ERC20Interface(_token).transfer(_to, _amount), "transfer failed");
    }
    function darknodeBalances(address _darknode, address _token) public view returns (uint256 balance) {
        return darknodeBalances[_darknode][_token];
    }
}

// dropped 1 malformed fragment(s) from the model output
