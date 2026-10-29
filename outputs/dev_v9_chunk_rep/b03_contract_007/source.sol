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

contract BankRoll {
    event OwnerWithdrawal(address, uint256);
    event UserWithdrawal(address, uint256);
    event ContractStopped();
    event UserDeposit(address, uint256);
    using SafeMath for uint256;
    address public owner;
    bool public isStopped = false;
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
        require(!isStopped);
        _;
    }
    modifier whenStopped() {
        require(isStopped);
        _;
    }

    function bankroll()
    public payable
    onlyOwner
    {
        emit UserDeposit(msg.sender, msg.value);
    }
    function stopContract()
    external
    onlyOwner
    whenNotStopped
    {
        isStopped = true;
        emit ContractStopped();
    }
    function userDeposit(bytes32 _key)
    external
    whenNotStopped
    payable
    {
        getUserDepositList[_key].push(msg.value);
        emit UserDeposit(msg.sender, msg.value);
    }
    function userWithdraw(address _to, uint256 _amount)
    external
    onlyOwner
    whenNotStopped
    {
        _to.transfer(_amount);
        emit UserWithdrawal(_to, _amount);
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function resumeContract() external onlyOwner whenStopped {
        isStopped = false;
        emit ContractResumed();
    }
    event ContractResumed();
    function ownerWithdraw(address _recipient, uint256 _amount) external onlyOwner{
        require(address(this).balance > _amount);

        _recipient.transfer(_amount);
        emit OwnerWithdrawal(_recipient, _amount);
    }
    function getUserDeposit(bytes32 _id) public view returns (uint256 deposit, uint256 index){
        if(getUserDepositList[_id].length == 0){
            return (deposit, 0);
        }else{
            deposit = getUserDepositList[_id][getUserDepositList[_id].length.sub(1)];
            index = getUserDepositList[_id].length.sub(1);
            return (deposit, index);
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
