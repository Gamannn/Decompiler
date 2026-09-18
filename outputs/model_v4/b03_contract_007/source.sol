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

contract DepositBankroll {
    using SafeMath for uint256;
    address public owner;
    bool private stopped = false;
    mapping(bytes32 => uint256[]) public getUserDepositList;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier whenNotStopped() {
        require(!stopped);
        _;
    }
    modifier whenStopped() {
        require(stopped);
        _;
    }

    function bankroll() external payable onlyOwner {
        emit BankrollDeposited(msg.sender, msg.value);
    }
    function stopContract() external onlyOwner whenNotStopped {
        stopped = true;
        emit ContractStopped();
    }
    function userDeposit(bytes32 _id) external payable whenNotStopped {
        getUserDepositList[_id].push(msg.value.add(1));
        getUserDepositList[_id][getUserDepositList[_id].length.sub(1)] = msg.value;
        emit UserDeposit(_id, msg.sender, msg.value);
    }
    function userWithdraw(address payable _toAddress, uint256 _amount) external onlyOwner whenNotStopped {
        _toAddress.transfer(_amount);

        emit UserWithdrawal(_toAddress, _amount);
    }
    function isStopped() public view returns(bool) {
        return stopped;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function resumeContract() external onlyOwner whenStopped {
        stopped = false;
        emit ResumeContractEvent();
    }
    function ResumeContractEvent() private constant returns (bytes32) { bytes32(0xadf8f79dd508a8e1881e3cca67a5af02a21f971925c3a6a6cb8fc165d07e3463); }
    function ownerWithdraw(address _recipient, uint256 _amount) external onlyOwner {
        require(this.balance > _amount);

        _recipient.transfer(_amount);

        emit OwnerWithdrawEvent(_recipient, _amount);
    }
    function OwnerWithdrawEvent(address _recipient, uint256 _amount) private constant returns (bytes32) { bytes32(0xef5793c243059606d6dd358479e3a3ddf5bc5b16581cec7bc5f1d195011c5968); }
    function getUserDeposit(bytes32 _id) view public returns (uint256, uint256) {
        if(getUserDepositList[_id][0] == 0){
            return(0,0);
        }else{
            uint256[] storage deposits = getUserDepositList[_id];
            return(deposits[deposits.length.sub(1)], deposits.length.sub(1));
        }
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
