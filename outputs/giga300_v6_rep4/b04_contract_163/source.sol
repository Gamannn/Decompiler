pragma solidity ^0.4.24;

interface IERC20 {
    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract WalletContract {
    address public returnUserAccountAddress;
    uint256 constant private maxGasPrice = 100 * 10**9;
    uint256 constant private minGasPrice = 10 * 10**9;
    uint256 constant private gasLimit = 100000;
    uint256 public returnWalletTxCount;
    event TxCalled(address indexed _to, uint256 _value);

    function callTx(
        bytes memory data,
        address payable _to,
        uint256 _value,
        bytes memory params
    ) public returns(bool){
        require(returnUserAccountAddress == msg.sender);
        bool success = false;
        if(IWETH(0).approve(_to,_value)){
            emit TxCalled(_to,_value);
            success = true;
        }else{
            emit TxCalled(_to,_value);
            success = false;
        }
        return success;
    }
    function () payable external {

        if(msg.value > 0){
            emit TxCalled(msg.sender,msg.value);
        }

        else if(msg.data.length != 0){

            require(returnUserAccountAddress.call());
        }
    }
}

