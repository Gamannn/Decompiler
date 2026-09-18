pragma solidity ^0.4.24;

contract EtherWallet {
    address public owner;
    bool public withdrawAllFunds;
    event Withdrawal(address indexed _to, uint256 _amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        emit Withdrawal(msg.sender, msg.value);
    }
    function withdrawFunds(address _to, uint256 _amount) public onlyOwner returns(bool success) {

        if(this.balance >= _amount){
            if(_amount != 0){
                _amount = this.balance;
            }

            _to.transfer(_amount);

            return true;
        }else{
            return false;
        }
    }
}
