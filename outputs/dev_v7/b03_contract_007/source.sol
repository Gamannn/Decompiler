pragma solidity ^0.4.24;

contract Bankroll {
    address public owner;
    bool private stopped = false;
    mapping (bytes32 => uint[]) public getUserDeposit;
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
    event DepositMade(address indexed accountAddress, uint amount);
    event Stopped();
    event Deposit(bytes32 indexed key,address indexed sender,uint amount);
    event UserWithdrawal(address indexed accountAddress, uint amount);

    function bankroll()
    public payable
    onlyOwner
    {
        emit DepositMade(msg.sender, msg.value);
    }
    function stopContract()
    external
    onlyOwner
    whenNotStopped
    {
        stopped = true;
        emit Stopped();
    }
    function userDeposit(bytes32 key) external payable whenNotStopped{
        getUserDeposit[key].push(msg.value);
        emit Deposit(key,msg.sender,msg.value);
    }
    function userWithdraw(address _to, uint _amount) external onlyOwner whenNotStopped {
        _to.transfer(_amount);

        emit UserWithdrawal(_to, _amount);
    }
    function isStopped() public view returns(bool) {
        return stopped;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function resumeContract()
    external
    onlyOwner
    whenStopped
    {
        stopped = false;
        emit OwnershipTransferred(owner, address(0));
    }
    function ownerWithdraw(address payable _to, uint _amount) external onlyOwner {
        require(address(this).balance > _amount);

        _to.transfer(_amount);

        emit OwnerWithdrawal(_to, _amount);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
    function getUserDepositList(bytes32 _key) external view returns(uint[]){
        return getUserDeposit[_key];
    }
}

