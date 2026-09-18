pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 _a, uint256 _b) internal pure returns (uint256 c) {

        if (_a == 0) {
            return 0;
        }

        c = _a * _b;
        assert(c / _a == _b);
        return c;
    }

    function div(uint256 _a, uint256 _b) internal pure returns (uint256) {

        return _a / _b;
    }

    function sub(uint256 _a, uint256 _b) internal pure returns (uint256) {
        assert(_b <= _a);
        return _a - _b;
    }

    function add(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        c = _a + _b;
        assert(c >= _a);
        return c;
    }
}

interface IERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract RenExBrokerage {
    using SafeMath for uint256;
    address public owner;
    string public VERSION;
    address constant public ETHEREUM = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    uint256 constant public SIGNAL_DELAY = 10 days;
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
    event SettlementContractUpdated(address indexed oldSettlementContract, address indexed newSettlementContract);
    event WithdrawalProcessed(
        address indexed trader,
        uint256 signalId,
        uint256 value,
        bool isDeposit
    );

    function updateRenExSettlementContract(address _newSettlementContract) external onlyOwner {
        emit SettlementContractUpdated(settlementContract, _newSettlementContract);
        settlementContract = _newSettlementContract;
    }
    function processTraderWithdrawal(address _trader, uint256 _signalId, uint256 _value, bool _isDeposit) internal {
        if (!_isDeposit) {
            require(traderBalances[_trader][ETHEREUM] >= _value, "insufficient balance");
        }
        traderBalances[_trader][ETHEREUM] = traderBalances[_trader][ETHEREUM].sub(_value);
        traderWithdrawalSignals[_trader][_signalId] = block.number.add(SIGNAL_DELAY);

        emit WithdrawalProcessed(_trader, _signalId, _value, _isDeposit);
    }
    function transferBalanceWithFee(address _token, address _from, address _to, uint256 _amount, uint256 _feePercent, address _brokerageAddress) external onlyOwner {
        require(traderBalances[_from][_token] >= _amount, "insufficient funds for fee");
        if (_token == ETHEREUM) {
            IERC20(_token).transfer(_to, _amount);
        } else {
            _transferTokens(_token, _from, _to, _amount.add(_feePercent.mul(_amount).div(10000)));
        }

        if (_amount > 0) {
            _settleFees(_amount, _token, _brokerageAddress);
        }
    }
    function _transferTokens(address _token, address _from, address _to, uint256 _amount) internal {
        IERC20(_token).transfer(_to, _amount);
    }
    function _settleFees(uint256 _amount, address _token, address _brokerageAddress) internal {
        uint256 fees = _amount.mul(10000).sub(5000);
        uint256 brokerageFee = fees.mul(100).div(10000);
        uint256 platformFee = fees.sub(brokerageFee);

        _updateTraderBalance(_token, _brokerageAddress, _amount.mul(5000).div(10000));
        _updateRewardVaultBalance(_token, _amount.mul(5000).div(10000));

        _updateTraderBalance(_token, _brokerageAddress, brokerageFee);
        _updateRewardVaultBalance(_token, platformFee);
    }
    function _updateTraderBalance(address _token, address _trader, uint256 _amount) internal {
        traderBalances[_trader][_token] = traderBalances[_trader][_token].add(_amount);
    }
    function _updateRewardVaultBalance(address _token, uint256 _amount) internal {
        traderBalances[rewardVaultContract][_token] = traderBalances[rewardVaultContract][_token].add(_amount);
    }
    function deposit(address _token, uint256 _amount) payable public {
        if (_token == ETHEREUM) {
            require(msg.value == _amount, "must match value parameter x value");
        } else {
            depositToken(_token, _amount);
        }
    }
    function depositToken(address _token, uint256 _amount) internal {
        IERC20 token = IERC20(_token);
        require(token.transferFrom(msg.sender, this, _amount));
        traderBalances[msg.sender][_token] = traderBalances[msg.sender][_token].add(_amount);
        emit Deposit(msg.sender, _token, _amount);
    }
    function updateBrokerVerifierContract(address _newAddress) external onlyOwner {
        emit BrokerVerifierContractUpdated(settlementContract, _newAddress);
        settlementContract = _newAddress;
    }
    function BrokerVerifierContractUpdated(address _oldAddress, address _newAddress) public;
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function signalBackupWithdraw(address _trader) public {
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

// dropped 2 malformed fragment(s) from the model output
