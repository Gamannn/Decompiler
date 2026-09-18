pragma solidity ^0.4.24;

contract DarknodePayment {
    using SafeMath for uint256;
    address public owner;
    string public constant VERSION = "0.1";
    address public constant ETHEREUM = 0xEeeeeEeeeEeEeEeEeEeeEEEeeeeEEeEeEeEeeEEE;
    DarknodeRegistry public darknodeRegistry;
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
      darknodeRegistry = DarknodeRegistry(_darknodeRegistry);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function withdraw(address tokenAddress, address darknodeAddress) public {

      require(darknodeRegistry.ownerOf(darknodeAddress) == msg.sender);

      if (tokenAddress == ETHEREUM) {
        uint256 balance = darknodeBalances[darknodeAddress][msg.sender];
        darknodeBalances[darknodeAddress][msg.sender] = 0;
        msg.sender.transfer(balance);
      } else {
        ERC20Basic token = ERC20Basic(tokenAddress);
        uint256 balance = token.balanceOf(darknodeAddress);
        darknodeBalances[darknodeAddress][msg.sender] = 0;
        token.transfer(msg.sender, balance);
      }
    }
}

// dropped 1 malformed fragment(s) from the model output
