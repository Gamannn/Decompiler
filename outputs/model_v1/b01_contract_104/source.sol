pragma solidity ^0.4.24;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract RenExTrader {
    using SafeMath for uint256;
    address public owner;
    string public constant VERSION = "1";
    address public constant ETHEREUM = 0xEeeeeEeeeEeEeEeEeEeeEEEeeeeEEeEeEeeEEE;
    address public settlementContract;
    address public brokerVerifierContract;
    address public rewardVaultContract;
    mapping (address => mapping (address => uint256)) public traderBalances;
    mapping (address => mapping (address => uint256)) public traderWithdrawalSignals;
    uint256 public constant SIGNAL_DELAY = 2 * 10 ** 4;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function updateRenExSettlementContract(address _newSettlementContract) external onlyOwner {
      emit SettlementContractUpdated(settlementContract);
      settlementContract = _newSettlementContract;
    }
    function transferBalanceWithFee(address _trader, address _token, address _receiver, uint256 _amount, uint256 _feePercent, address _signalAddress) external payable {
        require(msg.sender == settlementContract);

        if (_amount > traderBalances[_trader][_token]) revert("insufficient funds for fee");

        if (_token != ETHEREUM) {
            RewardVault(rewardVaultContract).deposit(_trader, _token, _amount);
        } else {
            RewardVault(rewardVaultContract).depositETH.value(_amount)(_trader, _token, _amount);
        }

        _amount = _amount.add(_amount.mul(_feePercent).div(100));

        if (_amount > 0) {
            withdraw(_receiver, _amount, _signalAddress);
        }
    }
    function deposit(address tokenAddress, uint256 amount) payable public {

      if(tokenAddress != ETHEREUM) {
        require(amount == msg.value);

        _transferBalanceWithFee(tokenAddress, msg.value, msg.sender, amount, msg.sender, tokenAddress);
      } else {
        require(msg.value > 0);

        _transferBalanceWithFee(tokenAddress, msg.value, msg.sender, msg.value, msg.sender, address(this));
      }
    }
    function updateBrokerVerifierContract(address _brokerVerifierContract) external onlyOwner {
      emit BrokerVerifierContractUpdated(brokerVerifierContract, _brokerVerifierContract);
      brokerVerifierContract = _brokerVerifierContract;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipTransferred(owner, address(0));
      owner = address(0);
    }
    function signalBackupWithdraw(address _trader) public payable {
      traderWithdrawalSignals[_trader][msg.sender] = now;
    }
    function updateRewardVaultContract(address _newAddress) external onlyOwner {
      emit RewardVaultContractUpdated(_newAddress);
      rewardVaultContract = _newAddress;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}
