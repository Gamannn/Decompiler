pragma solidity ^0.4.18;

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

contract ERC20BasicInterface {
    function totalSupply() public view returns (uint256);

    function balanceOf(address who) public view returns (uint256);

    function transfer(address to, uint256 value) public returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract Sale {
    using SafeMath for uint256;
    address public owner;
    ERC20BasicInterface tokenContract;
    address saleTokenAddress;
    address saleOwnerAddress;
    mapping (address => bool) public registered;
    mapping (address => uint256) public contributed;
    uint256 public baseEthCapPerAddress = 0.001 ether;
    uint256 public constant TIME_PERIOD_IN_SEC = 1 days;
    bytes32 public getOrderHash;
    bytes32 public getOrderMakerTokenAmount;
    bytes32 public getOrderTakerTokenAmount;
    address private orderSigner;
    address private takerTokenAddress;
    address private makerTokenAddress;
    address private feeRecipient;
    uint256 private takerTokenDecimalsMultiplier;
    uint256 private makerTokenDecimalsMultiplier;
    uint256 private takerTokenAmount;
    uint256 private makerTokenAmount;
    uint256 private startTimeInSec;
    uint256 private endTimeInSec;
    bool public isSaleInitialized = false;
    bool public isSaleFinished = false;
    uint256 private ethRaised;
    uint256 private tokensSold;
    uint256 private tokensToSell;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event OrderFilledEvent(
      address _taker,
      uint256 _takerTokenAmount,
      uint256 _makerTokenAmount,
      uint256 _ethReceived
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function initializeSale(
      address[5] _addresses,
      uint256[6] _values,
      uint8 _v,
      bytes32 _r,
      bytes32 _s,
      uint256 _startTimeInSec,
      uint256 _endTimeInSec
    ) external onlyOwner {

      require(_startTimeInSec > now && _startTimeInSec < _endTimeInSec);

      require(isValidSignature(orderSigner, getOrderHash(), _v, _r, _s));

      require(registered[_addresses[0]] && registered[_addresses[1]] && registered[_addresses[2]] && registered[_addresses[3]] && registered[_addresses[4]]);

      require(tokenContract.transferFrom(_addresses[0], _addresses[1], _values[0]));

      require(tokenContract.approve(this, _values[1]));

      require(tokenContract.transferFrom(_addresses[2], _addresses[3], _values[2]));

      require(tokenContract.approve(this, _values[3]));

      require(tokenContract.transferFrom(_addresses[4], _addresses[5], _values[4]));

      require(tokenContract.approve(this, _values[5]));

      takerTokenAddress = _addresses[0];
      makerTokenAddress = _addresses[2];

      takerTokenDecimalsMultiplier = 10 ** ERC20BasicInterface(takerTokenAddress).decimals();
      makerTokenDecimalsMultiplier = 10 ** ERC20BasicInterface(makerTokenAddress).decimals();

      takerTokenAmount = _values[0].mul(takerTokenDecimalsMultiplier);
      makerTokenAmount = _values[2].mul(makerTokenDecimalsMultiplier);

      startTimeInSec = _startTimeInSec;
      endTimeInSec = _endTimeInSec;

      isSaleInitialized = true;
    }
    function changeRegistrationStatuses(address[] addresses, bool status) external onlyOwner {
        require(!isSaleInitialized);
        for (uint i = 0; i < addresses.length; i++) {
            changeRegistrationStatus(addresses[i], status);
        }
    }
    function getEthCapPerAddress() public view returns (uint256) {
      if(now >= endTimeInSec || endTimeInSec == 0) {
        return 0;
      } else {
        uint256 timeLeft = endTimeInSec.sub(now).div(TIME_PERIOD_IN_SEC);
        return baseEthCapPerAddress.mul(2 ** timeLeft);
      }
    }
    function isValidSignature(
      address _signer,
      bytes32 _orderHash,
      uint8 _v,
      bytes32 _r,
      bytes32 _s
    )
    public view returns(bool)
    {
      bytes32 hash = keccak256(_orderHash);
      return ecrecover(hash, _v, _r, _s) == _signer;
    }
    function startTimeInSec() public view returns (uint256) {
      return startTimeInSec;
    }
    function fillOrderWithEth() external payable {
      require(isValidSignature(orderSigner, getOrderHash, msg.v, msg.r, msg.s));
      require(now > startTimeInSec && now < endTimeInSec);
      require(contributed[msg.sender] < baseEthCapPerAddress || registered[msg.sender]);
      require(tokensToSell > 0);

      uint256 ethValue = msg.value;
      uint256 tokensToSend = ethValue.mul(takerTokenAmount).div(1 ether);

      require(tokensToSend <= tokensToSell);

      tokensToSell = tokensToSell.sub(tokensToSend);
      tokensSold = tokensSold.add(tokensToSend);
      ethRaised = ethRaised.add(ethValue);
      contributed[msg.sender] = contributed[msg.sender].add(ethValue);

      require(tokenContract.transferFrom(saleOwnerAddress, msg.sender, tokensToSend));

      OrderFilledEvent(msg.sender, tokensToSend, makerTokenAmount, ethValue);
    }
    function changeRegistrationStatus(address _address, bool _status) external onlyOwner {
      if (!isSaleInitialized) {
        registered[_address] = _status;
      } else {
        revert();
      }
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

