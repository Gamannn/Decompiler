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

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract RenExBrokerage {
    using SafeMath for uint256;
    address public owner;
    string public VERSION = "1";
    address constant public ETHEREUM = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    address public settlementContract;
    address public brokerVerifierContract;
    address public rewardVaultContract;
    address constant public SIGNAL_DELAY = 0x2A300;
    mapping (address => mapping (address => uint)) public traderBalances;
    mapping (address => mapping (address => uint)) public traderWithdrawalSignals;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    event SettlementContractUpdated(address oldSettlementContract, address newSettlementContract);
    event BrokerVerifierContractUpdated(address oldAddress, address newAddress);
    event RewardVaultContractUpdated(address oldAddress, address newAddress);

    function updateRenExSettlementContract(address _newSettlementContract) external onlyOwner {
        emit SettlementContractUpdated(settlementContract, _newSettlementContract);
        settlementContract = _newSettlementContract;
    }
    function withdraw(address _tokenAddress, uint _amount, bytes _sig) public {
        address payable sender = msg.sender;

        if (_amount > 0) {
            require(IERC20(settlementContract).transfer(sender, _amount), "invalid signal");
        } else {
            require(traderWithdrawalSignals[sender][_tokenAddress] != 0, "not signaled");
            require((now - traderWithdrawalSignals[sender][_tokenAddress]) > SIGNAL_DELAY, "signal time remaining");
            delete traderWithdrawalSignals[sender][_tokenAddress];
        }

        processWithdrawal(_tokenAddress, sender, _amount, _sig);
    }
    function processWithdrawal(address _tokenAddress, address payable _trader, uint _amount, bytes memory _sig) internal {
        if (_tokenAddress == ETHEREUM) {
            _trader.transfer(_amount);
        } else {
            transferBalanceWithFee(_tokenAddress, _trader, msg.sender, _amount, 0, SIGNAL_DELAY);
        }
    }
    function transferBalanceWithFee(address _tokenAddress, address _trader, address _recipient, uint _amount, uint fee, address _signalBackup) public onlyOwner {

        require(_amount <= traderBalances[_trader][_tokenAddress], "insufficient funds for fee");

        if (_tokenAddress == ETHEREUM) {
            IERC20(_tokenAddress).transfer(rewardVaultContract, _amount);
        } else {
            IERC20(_tokenAddress).approve(settlementContract, _amount);
        }

        _updateTraderBalance(_tokenAddress, _trader, _recipient, _amount.add(fee));

        if (fee > 0) {
            _withdrawSignal(_tokenAddress, _trader, _signalBackup, fee);
        }
    }
    function _updateTraderBalance(address _tokenAddress, address _trader, address _recipient, uint _amount) internal {
        traderBalances[_trader][_tokenAddress] = traderBalances[_trader][_tokenAddress].sub(_amount);
        traderBalances[_recipient][_tokenAddress] = traderBalances[_recipient][_tokenAddress].add(_amount);
    }
    function _withdrawSignal(address _tokenAddress, address _trader, address _signalBackup, uint _amount) internal {
        traderWithdrawalSignals[_trader][_signalBackup] = traderWithdrawalSignals[_trader][_signalBackup].add(_amount);
    }
    function deposit(address _token, uint _value) payable public {
        address msgSender = msg.sender;

        if (_token == ETHEREUM) {
            require(_value == msg.value, "mismatched value parameter and tx value");
        } else {
            require(msg.value == 0, "unexpected ether transfer");
            transferBalanceWithFee(_token, msgSender, address(this), _value, 5000, SIGNAL_DELAY);
        }
    }
    function BalanceTransfer(address indexed _trader, address indexed _receiver, address indexed _token, uint _amount) public;
    function updateBrokerVerifierContract(address _newAddress) external onlyOwner {
        emit BrokerVerifierContractUpdated(settlementContract, _newAddress);
        brokerVerifierContract = _newAddress;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function signalBackupWithdraw(address _trader) external {
        traderWithdrawalSignals[msg.sender][_trader] = now;
    }
    function updateRewardVaultContract(address _newAddress) external onlyOwner {
        emit RewardVaultContractUpdated(rewardVaultContract, _newAddress);
        rewardVaultContract = _newAddress;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
}

