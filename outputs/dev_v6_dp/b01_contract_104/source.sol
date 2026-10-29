pragma solidity ^0.4.24;

interface ERC20Interface { function transfer(address to, uint256 value) external returns (bool); }

interface IERC20Allowance { function allowance(address owner, address spender) external view returns (uint256); function approve(address spender, uint256 value) external returns (bool); }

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

interface IERC20Token {
    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function allowance(address owner, address spender)
    external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value)
    external returns (bool);

    function transferFrom(address from, address to, uint256 value)
    external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(
      address indexed owner,
      address indexed spender,
      uint256 value
    );
}

contract RenExBroker {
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
    modifier onlySettlementContract() {
        require(msg.sender == settlementContract);
        _;
    }
    modifier onlyBrokerVerifierContract() {
        require(msg.sender == brokerVerifierContract);
        _;
    }
    event SettlementContractUpdated(address indexed oldSettlementContract, address indexed newSettlementContract);
    event Deposit(address indexed sender, IERC20Token indexed token, uint amount);
    event BrokerVerifierContractUpdated(address indexed oldAddress, address indexed newAddress);
    event RewardVaultContractUpdated(address indexed oldRewardVaultContract, address indexed newRewardVaultContract);

    function updateRenExSettlementContract(address _newSettlementContract) external onlyOwner {
        emit SettlementContractUpdated(settlementContract, _newSettlementContract);
        settlementContract = _newSettlementContract;
    }
    function withdraw(address _tokenAddress, uint _amount, bytes _data) external payable {
        address _trader = msg.sender;

        if (_amount > 0) {
            require(settlementContract.call(bytes4(keccak256("validateSignal(address,bytes)")), _trader, _data));
        }

        _transfer(_tokenAddress, _trader, _amount);

        if (_tokenAddress == ETHEREUM) {
            _trader.transfer(_amount);
        } else {
            _approveForVault(_tokenAddress, _trader, _amount);
        }
    }
    function _transfer(address _tokenAddress, address _to, uint _amount) internal {
        require(_amount > 0);
        require(traderBalances[msg.sender][_tokenAddress] >= _amount);

        traderBalances[msg.sender][_tokenAddress] = traderBalances[msg.sender][_tokenAddress].sub(_amount);

        if (_tokenAddress == ETHEREUM) {
            _to.transfer(_amount);
        } else {
            ERC20Interface(_tokenAddress).transfer(_to, _amount);
        }
    }
    function _approveForVault(address _tokenAddress, address _spender, uint _amount) internal {
        require(_amount > 0);
        require(traderBalances[_spender][_tokenAddress] >= _amount);

        if (IERC20Allowance(_tokenAddress).allowance(_spender, rewardVaultContract) < _amount) {
            IERC20Allowance(_tokenAddress).approve(rewardVaultContract, _amount);
        }
    }
    function transferBalanceWithFee(address _tokenAddress, address _trader, address _recipient, uint _amount, uint _feeAmount, address _signalSender) public onlySettlementContract {
        require(_amount <= traderBalances[_trader][_tokenAddress], "insufficient funds for fee");
        if (_tokenAddress == ETHEREUM) {
            IERC20(ETHEREUM).transfer(rewardVaultContract, _amount);
        } else {
            IERC20(_tokenAddress).approve(settlementContract, _amount);
        }
        _addTraderBalance(_tokenAddress, _trader, _recipient, _amount.add(_feeAmount));
        if (_feeAmount > 0) {
            _withdraw(_tokenAddress, _feeAmount, _signalSender);
        }
    }
    function _addTraderBalance(address _tokenAddress, address _trader, address _recipient, uint _amount) internal {
        traderBalances[_trader][_tokenAddress] = traderBalances[_trader][_tokenAddress].sub(_amount);
        traderBalances[_recipient][_tokenAddress] = traderBalances[_recipient][_tokenAddress].add(_amount);
    }
    function _withdraw(address _tokenAddress, uint _amount, address _signalSender) internal {
        if (_tokenAddress == ETHEREUM) {
            msg.sender.transfer(_amount);
        } else {
            IERC20(_tokenAddress).transfer(_signalSender, _amount);
        }
    }
    function deposit(IERC20Token token, uint amount) payable public {
        address sender = msg.sender;

        if (token == IERC20Token(ETHEREUM)) {
            require(amount == msg.value, "mismatched value parameter and tx value");
        } else {
            require(msg.value == 0, "unexpected ether transferred");

            require(token.transferFrom(sender, address(this), amount));
        }

        _deposit(token, sender, amount);
    }
    function _deposit(IERC20Token token, address sender, uint amount) internal {
        traderBalances[sender][token] = traderBalances[sender][token].add(amount);

        emit Deposit(sender, token, amount);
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
    function SIGNAL_DELAY()
    public
    view
    returns (uint)
    {
        return 10 days;
    }
    function updateRewardVaultContract(address _newRewardVaultContract) external onlyOwner {
        emit RewardVaultContractUpdated(rewardVaultContract, _newRewardVaultContract);
        rewardVaultContract = _newRewardVaultContract;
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

