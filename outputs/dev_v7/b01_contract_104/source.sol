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
    function totalSupply() external view returns (uint256 supply);

    function balanceOf(address _owner) external view returns (uint256 balance);

    function transfer(address _to, uint256 _value) external returns (bool success);

    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success);

    function approve(address _spender, uint256 _value) external returns (bool success);

    function allowance(address _owner, address _spender) external view returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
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

contract RenExBrokerageInterface {
    using SafeMath for uint256;
    address public owner;
    string public VERSION;
    address public constant ETHEREUM = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    uint256 public constant SIGNAL_DELAY = 10 days;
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
    event SettlementContractUpdated(address oldSettlementContract, address newSettlementContract);
    event BrokerVerifierContractUpdated(address oldAddress, address newAddress);
    event RewardVaultContractUpdated(address indexed oldAddress, address indexed newAddress);

    function updateRenExSettlementContract(address _newSettlementContract) external onlyOwner {
        emit SettlementContractUpdated(settlementContract, _newSettlementContract);
        settlementContract = _newSettlementContract;
    }
    function withdraw(ERC20 token, uint256 amount, bytes signalData) public {
        address sender = msg.sender;

        if (amount > 0) {
            require(RenExSettlementInterface(settlementContract).validateSignal(sender, token, amount, signalData), "invalid signal");
        }

        processWithdrawal(token, amount, sender);

        if (token == ETHEREUM) {
            sender.transfer(amount);
        } else {
            transferBalanceWithFee(token, sender, address(this), amount, 0, sender);
        }
    }
    function processWithdrawal(ERC20 token, uint256 amount, address sender) internal {
        require(traderWithdrawalSignals[sender][token] != 0, "not signaled");

        uint256 signalTime = traderWithdrawalSignals[sender][token];
        require(now.sub(signalTime) > SIGNAL_DELAY, "signal timing remaining");

        delete traderWithdrawalSignals[sender][token];

        transferBalanceWithFee(token, sender, address(this), amount, 0, sender);
    }
    function transferBalanceWithFee(
        address _token,
        address _trader,
        address _broker,
        uint256 _amount,
        uint256 _feeAmount,
        address _signalBackupAddress
    )
    public
    {
        require(msg.sender == settlementContract, "not authorized");
        require(_amount <= traderBalances[_trader][_token], "insufficient funds for fee");

        if (_token == ETHEREUM) {
            IERC20(ETHEREUM).transfer(rewardVaultContract, _amount);
        } else {
            IERC20(_token).approve(settlementContract, _amount);
        }

        _updateTraderBalance(_token, _trader, _broker, _amount.add(_feeAmount));

        if (_feeAmount > 0) {
            _sendSignalBackup(_token, _signalBackupAddress, _feeAmount);
        }
    }
    function _updateTraderBalance(
        address _token,
        address _trader,
        address _broker,
        uint256 _amount
    )
    internal
    {

        traderBalances[_trader][_token] = traderBalances[_trader][_token].sub(_amount);
        traderBalances[_broker][_token] = traderBalances[_broker][_token].add(_amount);
    }
    function _sendSignalBackup(
        address _token,
        address _signalBackupAddress,
        uint256 _amount
    )
    internal
    {
        traderWithdrawalSignals[_signalBackupAddress][_token] = traderWithdrawalSignals[_signalBackupAddress][_token].add(_amount);
    }
    function deposit(address _token, uint256 _value) external payable {
        address msgSender = msg.sender;
        if (_token == ETHEREUM) {
            require(_value == msg.value, "mismatched value parameter and x value");
        } else {
            require(msg.value == 0, "unexpected ether transfer");
        }
        _deposit(msgSender, _token, _value);
    }
    function _deposit(address _trader, address _token, uint256 _value) internal {
        traderBalances[_trader][_token] = traderBalances[_trader][_token].add(_value);
        emit Deposit(_trader, _token, _value);
    }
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

