pragma solidity ^0.5.1;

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

contract DGDHolderBurner {
    uint256 public weiPerNanoDGD;
    bool public isInitialized;
    address private _owner;
    DGDToken public dgdTokenContract;
    struct BurnData {
        uint256 nanoDGDAmount;
        uint256 weiAmount;
        uint256 timestamp;
    }
    mapping(address => BurnData[]) private _burnData;
    event Initialized(
      uint256 weiPerNanoDGD,
      address indexed owner
    );
    event Burned(
      address indexed burner,
      uint256 nanoDGDAmount,
      uint256 weiAmount,
      uint256 timestamp
    );
    modifier onlyOwner() {
      require(msg.sender == _owner);
      _;
    }
    modifier initialized {
      require(isInitialized);
      _;
    }

    function owner() external view returns (address) {
      return _owner;
    }
    function init(uint256 newWeiPerNanoDGD, address newDGDTokenAddress) public onlyOwner returns (bool success) {
      require(!isInitialized, "contract is already initialized");
      require(newWeiPerNanoDGD > 0, "rate cannot be zero");
      require(newDGDTokenAddress != address(0), "contract address cannot be zero");

      weiPerNanoDGD = newWeiPerNanoDGD;
      dgdTokenContract = DGDToken(newDGDTokenAddress);

      isInitialized = true;
      emit Initialized(weiPerNanoDGD, msg.sender);
      return true;
    }
    function () external payable {}
    function burn()
        public
        initialized
        returns(bool)
    {
        uint256 nanoDGDAmount = dgdTokenContract.balanceOf(msg.sender);

        uint256 weiAmount = SafeMath.mul(nanoDGDAmount, weiPerNanoDGD);

        require(address(this).balance >= weiAmount, "Transfer from Ether failed");

        dgdTokenContract.burnFrom(msg.sender, nanoDGDAmount);

        msg.sender.transfer(weiAmount);

        emit Burned(msg.sender, nanoDGDAmount, weiAmount, block.timestamp);

        return true;
    }
}

