pragma solidity ^0.4.18;

contract TokenExchange {
    address public owner;
    address constant internal burnAddress = 0x0;
    ERC20 public typeToken;
    uint256 public tokenDecimals;
    uint256 public unburnedTypeTokens;
    uint256 public weiPerWholeToken;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function burnAddress() public view returns (address) {
    	return burnAddress;
    }
    function changeOwner(address newOwner) external onlyOwner {
    	owner = newOwner;
    }
    function updateWeiPerWholeToken(uint256 _weiPerWholeToken) external onlyOwner {
    	weiPerWholeToken = _weiPerWholeToken;
    }
    function () payable public {}
    function exchangeTokens(uint256 amountInWeis) external payable {

      require(typeToken.transferFrom(msg.sender, address(this), amountInWeis));

      uint256 tokensReceived = safeDiv(amountInWeis * weiPerWholeToken, 1 ether);

      uint256 fee = safeDiv(tokensReceived, 10);

      msg.sender.transfer(fee);

      typeToken.transfer(owner, tokensReceived - fee);

      emit Transfer(msg.sender, address(this), amountInWeis, tokensReceived);
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
      if (b == 0) return 0;
      uint c = a / b;
      assert(a == b * c + a % b);
      return c;
    }
}

