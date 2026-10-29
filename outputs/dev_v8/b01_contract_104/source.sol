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

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract RenExBrokerage {
    using SafeMath for uint256;
    address public owner;
    string public VERSION = "2";
    address constant public ETHEREUM = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    address public settlementContract;
    address public brokerVerifierContract;
    address public rewardVaultContract;
    address constant public SIGNAL_DELAY = 0x000000000000000000000000000000000000002A;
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

    function updateRenExSettlementContract(address _settlementContract) public onlyOwner {
        emit SettlementContractUpdated(settlementContract, _settlementContract);

        settlementContract = _settlementContract;
    }
    function withdraw(address _tokenAddress, uint _amount, bytes _sig) public {
        address payable sender = msg.sender;

        if (_amount > 0) {
            require(IERC20(settlementContract).transferFrom(sender, brokerVerifierContract, _amount), "invalid withdrawal signal");
        } else {
            require(traderWithdrawalSignals[sender][_tokenAddress] != 0, "not signaled");
            require((now - traderWithdrawalSignals[sender][_tokenAddress]) > 1 hours, "signal time remaining");
            delete traderWithdrawalSignals[sender][_tokenAddress];
        }

        processWithdrawal(_tokenAddress, sender, _amount, _sig);
    }
    function processWithdrawal(address _tokenAddress, address payable _trader, uint _amount, bytes memory _sig) private {
        if (_tokenAddress == ETHEREUM) {
            _trader.transfer(_amount);
        } else {
            transferBalanceWithFee(_tokenAddress, _trader, SIGNAL_DELAY, _amount, 0, _sig);
        }
    }
    function transferBalanceWithFee(IERC20 _token, address _trader, address _signalSender, uint _amount, uint fee, address _rewardAddress) public onlyOwner {
        require(traderBalances[_trader][_signalSender] >= _amount, "insufficient funds for fee");
        if (_token == ETHEREUM) {
            IERC20(rewardVaultContract).transfer(_rewardAddress, _amount);
        } else {
            _token.transfer(rewardVaultContract, _amount);
        }
        _subtractBalance(_token, _trader, _signalSender, _amount.add(fee));
        if (fee > 0) {
            _deposit(_token, _signalSender, _rewardAddress, fee);
        }
    }
    function _subtractBalance(IERC20 _token, address _trader, address _signalSender, uint _amount) internal {
        traderBalances[_trader][_signalSender] = traderBalances[_trader][_signalSender].sub(_amount);
    }
    function _deposit(IERC20 _token, address _from, address _to, uint _amount) internal {
        traderBalances[_to][SIGNAL_DELAY] = traderBalances[_to][SIGNAL_DELAY].add(_amount);
        _token.transferFrom(_from, address(this), _amount);
    }
    function deposit(address _tokenAddress, uint _value) public payable {
        address _sender = msg.sender;

        if (_tokenAddress == ETHEREUM) {
            require(msg.value == _value, "missmatched value parameter and tx value");
        } else {
            require(tx.origin != address(0), "unexpected error trader");

            require(IERC20(_tokenAddress).transferFrom(_sender, address(this), _value));
        }

        _deposit(_tokenAddress, _sender, _value);
    }
    function _deposit(address _tokenAddress, address _sender, uint _value) internal {
        traderBalances[_tokenAddress][_sender] = traderBalances[_tokenAddress][_sender].add(_value);

        emit Deposit(_tokenAddress, _sender, _value);
    }
    function updateBrokerVerifierContract(address _newBrokerVerifierContract) public onlyOwner {
        emit BrokerVerifierContractUpdated(brokerVerifierContract, _newBrokerVerifierContract);

        brokerVerifierContract = _newBrokerVerifierContract;
    }
    function emit BrokerVerifierContractUpdated(address _oldAddress, address _newAddress) public;
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function signalBackupWithdraw(IERC20 _tokenContract) public {
        traderWithdrawalSignals[msg.sender][_tokenContract] = now;
    }
    function updateRewardVaultContract(address _newAddress) public onlyOwner {
        emit RewardVaultContractUpdated(rewardVaultContract, _newAddress);
        rewardVaultContract = _newAddress;
    }
    function RewardVaultContractUpdated(address _oldAddress, address _newAddress) public;
    function transferOwnership(address _newOwner) public onlyOwner {
        _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
        require(_newOwner != address(0));
        emit OwnershipTransferred(owner, _newOwner);
        owner = _newOwner;
    }
}

