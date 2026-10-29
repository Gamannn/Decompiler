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

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address _who) public view returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

interface BrokerVerifierInterface {
    function getTraderBrokerAddress(address _trader) external view returns (address);
    function getBrokerTraderCount(address _broker) external view returns (uint256);
    function getBrokerTotalDeposits(address _broker) external view returns (uint256);
    function getBrokerDeposit(address _broker, uint256 _index) external view returns (address);
    function getBrokerTraderDeposit(address _broker, address _trader) external view returns (uint256);
    function getBrokerPendingWithdrawal(address _broker, address _trader) external view returns (uint256);
    function setPendingWithdrawal(address _trader, uint256 _amount) external payable;
    function removePendingWithdrawal(address _trader) external;
    function getPendingWithdrawal(address _trader) external view returns (uint256);
    function getPendingWithdrawalSignal(address _trader) external view returns (bytes memory);
    function setPendingWithdrawalSignal(address _trader, bytes calldata _signal) external;
    function removePendingWithdrawalSignal(address _trader) external;
    function getPendingWithdrawalSignalExpirationTime(address _trader) external view returns (uint256);
    function getBrokerPendingWithdrawalSignal(address _broker, uint256 _index) external view returns (address);
    function getBrokerPendingWithdrawalAmount(address _broker, address _trader) external view returns (uint256);
    function getBrokerPendingWithdrawalSignal(address _broker, address _trader) external view returns (bytes memory);
    function removeExpiredPendingWithdrawals() external;
}

contract IERC20 is ERC20Basic {
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );

    function allowance(address _owner, address _spender) public view returns (uint256);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool);
    function approve(address _spender, uint256 _value) public returns (bool);
    function updateRenExSettlementContract(address _newSettlementContract) external {
        require(msg.sender == owner);
        emit SettlementContractUpdated(address(settlementContract), _newSettlementContract);
        settlementContract = SettlementInterface(_newSettlementContract);
    }
    function rewardVaultContract() public view returns (address) {
        return _rewardVaultContract;
    }
    function withdraw(
        address _trader,
        uint256 _amount,
        bytes calldata _signal
    ) external {
        address broker = msg.sender;
        require(int256(_amount) > 0, "invalid signal");
        require(brokerVerifierContract().removePendingWithdrawalSignal(msg.sender));
        processWithdrawal(_trader, _amount, broker, _signal);
        if (_signal.length == 32 && abi.decode(_signal, (address)) == address(0xdeadDEADdeadDEADDeadDEADdeadDEADdead)) {
            broker.transfer(_amount);
        } else {
            transferBalanceWithFee(broker, msg.sender, _signal, _amount, 0, address(0x0));
        }
    }
    function processWithdrawal(
        address _trader,
        uint256 _amount,
        address _sender,
        bytes memory _signal
    ) private {
        require(traderBalances(_trader, _sender) != 0, "not signed");
        require(now - traderWithdrawalSignals(_trader, _sender) > SIGNAL_DELAY(), "signal time remaining");

        traderBalances[_trader][_sender] = 0;
    }
    function transferBalanceWithFee(
        address _token,
        address _from,
        address _to,
        uint256 _feeAmount,
        uint256 _transferAmount,
        address _feeRecipient
    ) external onlyOwner {
        require(_transferAmount <= traderBalances[_from][_token], "insufficient funds for fee");

        if (_token == ETHEREUM()) {
            _transferAmount.add(_feeAmount).safeTransfer(_to, _feeRecipient);
        } else {
            IERC20(_token).transfer(_to, _transferAmount.add(_feeAmount));
        }

        if (_transferAmount > 0) {
            traderBalances[_from][_token] = traderBalances[_from][_token].sub(_transferAmount.add(_feeAmount));
        }
    }
    function deposit(address _token, uint256 _value) external payable {
        address msgSender = msg.sender;

        if (_token == ETHEREUM()) {
            require(msg.value == _value, "invalid value parameter ax x value");
        } else {
            require(msg.value == 0, "unexpected ether transfer");

            transferBalanceWithFee(_token, msgSender, address(this), _value, 0, address(0));
        }

        _deposit(_token, msgSender, _value);
    }
    function _deposit(address _token, address _sender, uint256 _value) private {
        balances[_token][_sender] = balances[_token][_sender].add(_value);

        emit Deposit(_token, _sender, _value);
    }
    function updateBrokerVerifierContract(address _newContract) external {
        require(msg.sender == owner);
        emit BrokerVerifierContractUpdated(VERSION(), _newContract);
        brokerVerifierContract_ = BrokerVerifierInterface(_newContract);
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function signalBackupWithdraw(address _trader) external {
        traderWithdrawalSignals[msg.sender][_trader] = block.timestamp;
    }
    function traderBalances(address _trader, address _marginToken) public view returns (uint256) {
        return balances[_trader][_marginToken];
    }
    function SIGNAL_DELAY() public pure returns (uint256) {
        return 1 days;
    }
    function updateRewardVaultContract(address _newContract) external {
        require(msg.sender == owner);
        emit RewardVaultContractUpdated(_newContract);
        rewardVaultContract = _newContract;
    }
    function settlementContract() public view returns (address) {
        return _settlementContract;
    }
    function transferOwnership(address _newOwner) public {
        require(msg.sender == owner);
        emit OwnershipTransferred(owner, _newOwner);
        owner = _newOwner;
    }
    function ETHEREUM() public pure returns (address) {
        return 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    }
    function traderWithdrawalSignals(address _trader, address _marginToken) external view returns (bytes memory) {
        return withdrawalSignals[_trader][_marginToken];
    }
    function VERSION() public view returns (string memory version) {
        return _VERSION;
    }
    function brokerVerifierContract() public view returns (BrokerVerifierInterface) {
        return BrokerVerifierInterface(brokerVerifierContractAddress_);
    }
}
