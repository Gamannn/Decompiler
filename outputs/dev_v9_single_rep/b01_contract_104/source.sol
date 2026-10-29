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

contract IBrokerVerifier {
    using SafeMath for uint256;
    address public owner;
    string public VERSION;
    address public settlementContract;
    address public brokerVerifierContract;
    address public rewardVaultContract;
    address constant public ETHEREUM = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    uint256 constant public SIGNAL_DELAY = 2 days;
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
    modifier onlyPayloadSize(uint size) {
       assert(msg.data.length >= size + 4);
       _;
    }

    function updateBrokerVerifierContract(address _brokerVerifierAddress) external onlyOwner {
        brokerVerifierContract = _brokerVerifierAddress;
    }
    function updateRenExSettlementContract(address _settlementAddress) external onlyOwner {
        settlementContract = _settlementAddress;
    }
    function updateRewardVaultContract(address _rewardVaultAddress) external onlyOwner {
        rewardVaultContract = _rewardVaultAddress;
    }
    function withdraw(address _traderAddress, uint256 _signalNonce, bytes _signalData) external {
        address payable sender = msg.sender;
        if (_signalData.length > 0) {
            require(IBrokerVerifier(brokerVerifierContract).verifyWithdrawalSignal(_traderAddress, sender, _signalNonce, _signalData),
                "invalid withdrawal signal");
        } else {
            require(traderWithdrawalSignals[_traderAddress][sender] != 0, "not signaled");
            require(block.timestamp - traderWithdrawalSignals[_traderAddress][sender] > SIGNAL_DELAY, "signal time remaining");
            delete traderWithdrawalSignals[_traderAddress][sender];
        }
        processWithdrawal(sender, _traderAddress, _signalData);
    }
    function processWithdrawal(address payable _sender, address _traderAddress, bytes memory _signalData) internal {
        address tokenAddress;
        uint256 amount;
        address destinationAddress;
        uint256 feePercentage;
        address feeDestination;
        (tokenAddress, amount, destinationAddress, feePercentage, feeDestination) = parseSignalData(_signalData);

        if (tokenAddress == ETHEREUM) {
            if (!_sender.send(amount)) revert();
        } else {
            transferBalanceWithFee(tokenAddress, _sender, destinationAddress, amount, feePercentage, feeDestination);
        }
    }
    function parseSignalData(bytes memory _signalData) internal pure returns (
        address tokenAddress,
        uint256 amount,
        address destinationAddress,
        uint256 feePercentage,
        address feeDestination
    ) {
        tokenAddress = address(
            uint256(
                bytes32(
                    uint256(
                        keccak256(
                            _signalData[0:68]
                        )
                    )
                )
            )
        );
        amount = uint256(
            bytes32(
                uint256(
                    keccak256(
                        _signalData[68:136]
                    )
                )
            )
        );
        destinationAddress = address(
            uint256(
                bytes32(
                    uint256(
                        keccak256(
                            _signalData[136:204]
                        )
                    )
                )
            )
        );
        feePercentage = uint256(
            bytes32(
                uint256(
                    keccak256(
                        _signalData[204:272]
                    )
                )
            )
        );
        feeDestination = address(
            uint256(
                bytes32(
                    uint256(
                        keccak256(
                            _signalData[272:]
                        )
                    )
                )
            )
        );
    }
    function transferBalanceWithFee(address _tokenAddress, address _from, address _to, uint256 _amount, uint256 fee, address feeRecipient) external onlyPayloadSize(6 * 32) {
        require(traderBalances[_from][_tokenAddress] >= _amount, "insufficient funds for fee");
        if (_tokenAddress == ETHEREUM) {
            IERC20(_tokenAddress).transfer(feeRecipient, fee);
            super.transferBalanceWithFee(_tokenAddress, _from, _to, _amount.add(fee), feeRecipient);
        } else {
            IERC20(_tokenAddress).transferFrom(_from, _to, _amount);
            IERC20(_tokenAddress).transfer(feeRecipient, fee);
            super.transferBalanceWithFee(_tokenAddress, _from, _to, _amount.add(fee), feeRecipient);
        }
    }
    function deposit(address _token, uint256 _value) external payable {
        address msgSender = msg.sender;
        if (_token == ETHEREUM) {
            require(msg.value == _value, "mismatched value parameter and tx value");
        } else {
            require(msg.value == 0, "unexpected ether transfer");

            require(IERC20(_token).transferFrom(msgSender, this, _value));
        }
        _updateBalance(msgSender, _token, _value);
    }
    function _updateBalance(address _trader, address _token, uint256 _value) internal {
        traderBalances[_trader][_token] = traderBalances[_trader][_token].add(_value);
        emit BalanceUpdated(_trader, _token, traderBalances[_trader][_token]);
    }
    function BalanceUpdated(address _trader, address _token, uint256 _balance) internal;
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function signalBackupWithdraw(address _traderAddress) external {
        traderWithdrawalSignals[msg.sender][_traderAddress] = block.timestamp;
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

