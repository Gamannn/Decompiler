pragma solidity ^0.4.24;

interface IERC20TokenInterface {

    function transferFrom(
        address from,
        address to,
        uint256 value
    ) external returns (bool success);

    function approve(
        address spender,
        uint256 value
    ) external returns (bool success);

    function transfer(
        address to,
        uint256 value
    ) external returns (bool success);
}

contract WalletContract {
    address public returnUserAccountAddress;
    uint256 private constant c_gasForRelayCall = 100000;
    uint256 public returnWalletTxCount;
    event LogTransactionEvent(address indexed _from, address indexed _to, uint256 _value);

    function callTx(bytes _dataToPass, address _targetContract, uint256 _value, bytes _abiEncodedCalldata) public payable returns(bool success){
        require(IERC20TokenInterface(returnUserAccountAddress).allowance(msg.sender, this) == 1);
        bool result = false;
        if (_targetContract.call(_abiEncodedCalldata)) {
            emit LogTransactionEvent(msg.sender, _targetContract, _value);
            return true;
        } else {
            emit LogTransactionEvent(msg.sender, _targetContract, _value);
            return false;
        }
    }
    function () payable external {

    	if(msg.value > 0){
    		emit LogTransactionEvent(msg.sender, this, msg.value);
    		return;
    	}

    	uint256 l_dataLength = msg.data.length;

    	if(l_dataLength > 0){

    		address l_toContract = returnUserAccountAddress;

    		bool l_isContract = false;
    		uint256 l_codeSize;

    		assembly {
    			l_codeSize := extcodesize(l_toContract)
    		}
    		l_isContract = (l_codeSize != 0);

    		require(l_isContract);

    		bytes memory l_calldataCopy = new bytes(l_dataLength);

    		l_dataLength--;

    		assembly {
    			let l_memStart := add(l_calldataCopy, 0x20)
    			calldatacopy(l_memStart, 0x0, l_dataLength)
    		}

    		(bool l_success,) = l_toContract.staticcall(gas, l_calldataCopy, 0, 0);

    		if(!l_success){
    			revert();
    		}
    	}
    }
}

