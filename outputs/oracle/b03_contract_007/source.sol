pragma solidity ^0.4.24;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract GoodLuckCasino {
    using SafeMath for uint;
    address public owner;
    bool public isStopped;
    mapping (bytes32 => uint[]) depositList;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    event LOG_Deposit(bytes32 userID, address walletAddr, uint amount);
    event LOG_Withdraw(address user, uint amount);
    event LOG_Bankroll(address sender, uint value);
    event LOG_OwnerWithdraw(address _to, uint _val);
    event LOG_ContractStopped();
    event LOG_ContractResumed();
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyIfNotStopped {
        require(!isStopped);
        _;
    }
    modifier onlyIfStopped {
        require(isStopped);
        _;
    }

    function bankroll() payable public onlyOwner {
        emit LOG_Bankroll(msg.sender, msg.value);
    }
    function stopContract() public onlyOwner onlyIfNotStopped {
        isStopped = true;
        emit LOG_ContractStopped();
    }
    function userDeposit(bytes32 _userID) payable public onlyIfNotStopped {
        depositList[_userID].push(msg.value);
        emit LOG_Deposit(_userID, msg.sender, msg.value);
    }
    function userWithdraw(address _to, uint _amount) public onlyOwner onlyIfNotStopped{
        _to.transfer(_amount);
        emit LOG_Withdraw(_to, _amount);
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function resumeContract() public onlyOwner onlyIfStopped {
        isStopped = false;
        emit LOG_ContractResumed();
    }
    function ownerWithdraw(address _to, uint _val) public onlyOwner{
        require(address(this).balance > _val);
        _to.transfer(_val);
        emit LOG_OwnerWithdraw(_to, _val);
    }
    function getUserDeposit(bytes32 _userID) view public returns (uint latestDepositValue, uint depositListLength) {
        if(depositList[_userID].length == 0){
            latestDepositValue = 0;
            depositListLength = 0;
        }else{
            latestDepositValue = depositList[_userID][depositList[_userID].length.sub(1)];
            depositListLength = depositList[_userID].length;
        }
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function getUserDepositList(bytes32 _userID) view public returns (uint[]) {
        return depositList[_userID];
    }
}
