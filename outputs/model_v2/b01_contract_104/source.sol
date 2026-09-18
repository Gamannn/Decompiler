pragma solidity ^0.4.24;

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

interface IERC20 {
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

contract RenEx {
    using SafeMath for uint256;
    address public owner;
    string public constant VERSION = "v2";
    string public constant SIGNAL_DELAY = "20 minutes";
    address public constant ETHEREUM = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    address private _owner;
    address public settlementContract;
    address public brokerVerifierContract;
    address public rewardVaultContract;
    mapping (address => mapping (address => uint256)) public traderBalances;
    mapping (address => mapping (address => uint256)) public traderWithdrawalSignals;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    event SettlementContractUpdated(address indexed oldAddress, address indexed newAddress);
    event BrokerVerifierContractUpdated(address indexed _brokerVerifierContract);
    event RewardVaultContractUpdated(address indexed _rewardVaultContract);

    function updateRenExSettlementContract(address _settlementContract) external onlyOwner {
        emit SettlementContractUpdated(settlementContract, _settlementContract);
        settlementContract = _settlementContract;
    }
    function transferBalanceWithFee(address _tokenAddress, address _from, address _to, uint256 _amount, uint256 _feeAmount, address _signalSender) public {
        require(msg.sender == settlementContract, "not authorized");
        require(_amount <= traderBalances[_from][_tokenAddress], "insufficient funds for fee");

        if (_tokenAddress != ETHEREUM) {
            IERC20 token = IERC20(_tokenAddress);
            token.transfer(_to, _amount);
            _transferBalance(tokenAddress, _from, _to, _amount, _signalSender);
        } else {
            _transferBalance(ETHEREUM, _from, _to, _amount, _signalSender);
        }
    }
    function _transferBalance(address _tokenAddress, address _from, address _to, uint256 _amount, address _signalSender) internal {
        traderBalances[_from][_tokenAddress] = traderBalances[_from][_tokenAddress].sub(_amount);
        traderBalances[_to][_tokenAddress] = traderBalances[_to][_tokenAddress].add(_amount);
        traderWithdrawalSignals[_to][_tokenAddress] = now.add(1 hours);
        emit WithdrawalSignalSent(_signalSender, _to, _tokenAddress, _amount);
    }
    function deposit(address tokenAddress, uint256 amount) external payable {
        if(tokenAddress == ETHEREUM){
            require(amount == msg.value, "must match value per trade x value");
        } else {
            require(msg.value == 0, "unexpected ether transfer");
        }
        _deposit(tokenAddress, amount, msg.sender);
    }
    function _deposit(address tokenAddress, uint256 amount, address sender) internal {
        traderBalances[tokenAddress][sender] = traderBalances[tokenAddress][sender].add(amount);
        emit Deposit(tokenAddress, sender, amount);
    }
    function updateBrokerVerifierContract(address _brokerVerifierContract) external onlyOwner {
        emit BrokerVerifierContractUpdated(_brokerVerifierContract);
        brokerVerifierContract = _brokerVerifierContract;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function signalBackupWithdraw(address _trader) external {
        traderWithdrawalSignals[msg.sender][_trader] = now;
    }
    function traderBalances(address _trader, address _token) public view returns (uint256) {
      return traderBalances[_trader][_token];
    }
    function updateRewardVaultContract(address _rewardVaultContract) external onlyOwner {
        emit RewardVaultContractUpdated(_rewardVaultContract);
        rewardVaultContract = _rewardVaultContract;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function traderWithdrawalSignals(address _trader, address _token) public view returns (uint256) {
      return traderWithdrawalSignals[_trader][_token];
    }
}

// dropped 1 malformed fragment(s) from the model output
