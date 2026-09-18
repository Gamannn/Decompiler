pragma solidity ^0.4.24;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract DepositBankroll {
    using SafeMath for uint256;
    address public owner;
    bool public isStopped;
    mapping(bytes32 => uint256[]) public userDeposit;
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
      require(!isStopped);
      _;
    }
    modifier whenStopped() {
      require(isStopped);
      _;
    }

    function bankroll() payable public onlyOwner {
      emit OwnershipTransferred(owner, msg.sender);
    }
    function stopContract()
    public
    onlyOwner
    whenNotStopped
    {
      isStopped = true;
      emit OwnershipRenounced(owner);
    }
    function userDeposit(bytes32 _userId) payable public whenNotStopped {
      uint256 depositId = userDeposit[_userId].length.add(1);
      userDeposit[_userId].push(depositId);
      emit Deposit(_userId, msg.value);
    }
    function userWithdraw(address _to, uint256 _amount) external onlyOwner whenStopped {
      _to.transfer(_amount);

      emit UserWithdrawal(_to, _amount);
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function resumeContract()
    public
    onlyOwner
    whenStopped
    {
      isStopped = false;
      emit OwnershipTransferred(owner, address(0));
    }
    function ownerWithdraw(address _recipient, uint256 _amount) external onlyOwner {
      require(_amount <= this.balance);

      _recipient.transfer(_amount);

      emit OwnerWithdrawal(_recipient, _amount);
    }
    function getUserDeposit(bytes32 _userAddress) public view returns(uint256 depositAmount, uint256 depositTime){
      if(userDeposit[_userAddress].length == 0){
        return(0,0);
      }else{
        depositAmount = userDeposit[_userAddress][userDeposit[_userAddress].length.sub(1)];
        depositTime = userDeposit[_userAddress].length.sub(1);
      }
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function getUserDepositList(bytes32 _userAddress) public view returns(uint256[]){
      return userDeposit[_userAddress];
    }
}
