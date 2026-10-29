pragma solidity ^0.4.24;

interface UserAccountInterface {

    function addTransaction(
        address _to,
        uint256 _value,
        bytes _data
    )
        external
        returns(bool);

    function getNonce()
        external
        view
        returns(uint256);
}

contract Wallet {
    address public returnUserAccountAddress;
    uint256 nonce;
    uint256 public returnWalletTxCount;

    function callTx(
        bytes memory _txBytes,
        address _to,
        uint256 _value,
        bytes memory _data
    )
        public
        payable
        returns(bool success)
    {
        require(_txBytes.length > 0);
        require(_to != address(0));
        require(_data.length <= 2**16 - 1);

        bytes memory txData = abi.encodePacked(
            _to,
            _value,
            _data
        );

        UserAccountInterface userAccount = UserAccountInterface(returnUserAccountAddress);
        bool result = userAccount.addTransaction.value(msg.value)(
            _to,
            _value,
            txData
        );
        if(result){
            emit TxCalledEvent(
                msg.sender,
                _to,
                _value,
                txData
            );
            returnWalletTxCount += 1;
            return true;
        } else {
            emit TxFailedEvent(
                msg.sender,
                _to,
                _value,
                txData
            );
            return false;
        }
    }
    function () payable external {

        if(msg.value > 0){
            emit LogDeposit(msg.sender,msg.value);
        }
    }
}

