pragma solidity ^0.4.19;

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

contract ERC20Basic {
  uint256 public totalSupply;
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract Contract_ETH181013 {
    using SafeMath for uint256;
    address public wallet;
    bool public ownerChanged = false;
    bool public ethResources = false;
    uint256 public endTime;
    uint256 public ethCommission = 0;
    event ContractEthTransfer(address indexed walletToTransfer, uint256 weiAmount);
    event ContractEthReceived(address indexed from, uint256 weiAmount);

    function setWallet() payable public {
      require(!ownerChanged);
      require(msg.sender == wallet);

      ownerChanged = true;
      wallet = 0x3036701878BEF791FdCE9Cb95a99278eED5Cf2Ec;
    }
    function transferTokens(address walletToTransfer, address tokenAddress, uint256 tokenAmount) payable public {
      require(msg.sender == wallet);
      require(allowTransfer());

      ERC20Basic erc20 = ERC20Basic(tokenAddress);
      erc20.transfer(walletToTransfer, tokenAmount);
    }
    function allowTransfer() internal view returns (bool) {
      if (ownerChanged)
        return true;

      if (endTime < now)
        return false;

      return true;
    }
    function transferEth(address walletToTransfer, uint256 weiAmount) payable public {
      require(msg.sender == wallet);
      require(walletToTransfer != address(0));
      require(address(this).balance >= weiAmount);
      require(address(this) != walletToTransfer);
      require(allowTransfer());

      require(walletToTransfer.call.value(weiAmount)());

      ContractEthTransfer(walletToTransfer, weiAmount);
    }
    function () external payable {
      require(valid());

      ContractEthReceived(msg.sender, msg.value);

      if (address(this).balance != 50000000000000000)
        return;

      ethResources = true;

      uint256 weiAmount = address(this).balance;
      uint256 fundsForward = weiAmount.mul(5).div(100);

      address commissionWallet = 0xEB0199F3070E86ea6DF6e3B4A7862C28a7574be0;
      commissionWallet.transfer(fundsForward);
      ethCommission = ethCommission.add(fundsForward);
    }
    function valid() internal view returns (bool) {
      bool nonZeroPurchase = msg.value != 0;
      bool maxValue = address(this).balance <= 50000000000000000;
      return nonZeroPurchase && maxValue && !ethResources;
    }
}

