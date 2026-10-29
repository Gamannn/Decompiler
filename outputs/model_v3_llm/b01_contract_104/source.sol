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

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract RenExEthGateway {
    using SafeMath for uint256;
    address public owner;
    string public VERSION;
    address constant public ETHEREUM = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    address public settlementContract;
    address public brokerVerifierContract;
    address public rewardVaultContract;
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
    event SettlementContractUpdated(address oldAddress, address newAddress);
    event Burn(address indexed token, address indexed burner, uint value);
    event BrokerVerifierContractUpdated(address indexed _brokerVerifierContract);
    event RewardVaultContractUpdated(address oldAddress, address newAddress);

    function updateRenExSettlementContract(address _newAddress) external onlyOwner {
        emit SettlementContractUpdated(settlementContract, _newAddress);
        settlementContract = _newAddress;
    }
    function transferBalanceWithFee(address _token, address _from, address _to, uint _amount, uint _feePercent, address _brokerAddress) public {
        require(msg.sender == settlementContract, "not authorized");
        require(_amount > traderBalances[_from][_token], "insufficient funds for fee");

        if (_token == ETHEREUM) {
            IERC20 token = IERC20(_token);
            token.transfer(_to, _amount);
        } else {
            transferToVaultAndBurn(_token, _from, _to, _amount, _feePercent, _brokerAddress);
        }
    }
    function transferToVaultAndBurn(address _token, address _from, address _to, uint _amount, uint _feePercent, address _brokerAddress) internal {
        uint feeAmount = _amount.mul(_feePercent).div(10000);
        uint burnAmount = _amount.sub(feeAmount);
        traderBalances[_from][_token] = traderBalances[_from][_token].sub(_amount);

        IERC20 token = IERC20(_token);
        token.transfer(rewardVaultContract, feeAmount);
        token.transfer(_to, burnAmount);

        if (burnAmount > 0) {
            emit Burn(_token, _to, burnAmount);
        }
    }
    function deposit(address _token, uint _amount) external payable {
        if (_token == ETHEREUM) {
            require(_amount == msg.value, "must match value parameter x value");
        } else {
            depositInternal(_token, _amount, msg.sender);
        }
    }
    function depositInternal(address _token, uint _amount, address _trader) internal {
        traderBalances[_token][_trader] = traderBalances[_token][_trader].add(_amount);

        emit Deposit(_token, _trader, _amount);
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
        traderWithdrawalSignals[msg.sender][_trader] = block.timestamp;
    }
    function traderBalances(address _trader, address _token) public view returns (uint) {
        return traderBalances[_trader][_token];
    }
    function SIGNAL_DELAY()
    public
    constant
    returns (uint)
    {
        return 1 days;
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
    function traderWithdrawalSignals(address _trader, address _token) public view returns (uint) {
        return traderWithdrawalSignals[_trader][_token];
    }
}

// dropped 1 malformed fragment(s) from the model output
