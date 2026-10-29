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
    event DepositMade(bytes32 indexed betHash, address indexed depositerAddress, uint256 amount);
    event UserWithdrawal(address indexed toAddress, uint256 amount);

    function bankroll()
    public
    payable
    onlyOwner
    {
        emit DepositMade(msg.sender, msg.value);
    }
    function DepositMade(address, uint256) internal;
    function stopContract()
    public
    onlyOwner
    whenNotStopped
    {
        isStopped = true;
        emit StopContract();
    }
    function userDeposit(bytes32 _betHash) external payable whenNotStopped{
        getUserDepositList[_betHash].push(msg.value);
        emit DepositMade(_betHash, msg.sender, msg.value);
    }
    function userWithdraw(address payable _toAddress, uint256 _amount) external onlyOwner whenNotStopped {
        _toAddress.transfer(_amount);

        emit UserWithdrawal(_toAddress, _amount);
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function resumeContract()
    onlyOwner
    whenStopped
    public
    {
        isStopped = false;
        emit OwnershipTransferred(owner, address(0));
    }
    function ownerWithdraw(address payable _toAddress, uint256 _amount) external onlyOwner {
        require(address(this).balance > _amount);

        _toAddress.transfer(_amount);

        emit OwnershipTransferred(owner, _toAddress);
    }
    function getUserDeposit(bytes32 _id) public view returns (uint256 depositAmount, uint256 numberOfDeposits){
        if(getUserDepositList[_id].length == 0){
            return (0,0);
        }else{
            return (getUserDepositList[_id][getUserDepositList[_id].length.sub(1)], getUserDepositList[_id].length);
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

