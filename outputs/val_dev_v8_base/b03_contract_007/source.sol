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
    mapping(bytes32 => uint[]) public getUserDeposit;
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
    external payable
    onlyOwner
    {
        emit Deposit(msg.sender, msg.value);
    }
    function stopContract()
    public
    onlyOwner
    whenNotStopped
    {
        isStopped = true;
        emit Stopped();
    }
    function userDeposit(bytes32 _key)
    public
    whenNotStopped
    payable
    {
        getUserDeposit[_key].push(msg.value);
        emit UserDeposit(msg.sender, _key, msg.value);
    }
    function userWithdraw(address _to, uint256 _amount)
    public
    onlyOwner
    whenNotStopped
    {
        _to.transfer(_amount);

        emit UserWithdraw(_to, _amount);
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function resumeContract() external onlyOwner whenStopped {
        isStopped = false;
        emit ContractResumed();
    }
    function emit ContractResumed();
    function ownerWithdraw(address payable _recipient, uint256 _amount) external onlyOwner {
        require(address(this).balance > _amount);

        _recipient.transfer(_amount);
        emit OwnerWithdrawal(_recipient, _amount);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
    function getUserDepositList(bytes32 _id) external view returns (uint[] memory){
        return getUserDeposit[_id];
    }
}

