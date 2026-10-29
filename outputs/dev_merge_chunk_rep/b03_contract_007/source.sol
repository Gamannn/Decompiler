pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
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
        emit Deposit(_key, msg.value);
    }
    function userWithdraw(address _to, uint256 _amount)
    public
    onlyOwner
    whenStopped
    {
        _to.transfer(_amount);
        emit Withdrawal(_to, _amount);
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function resumeContract() external onlyOwner whenStopped {
        isStopped = false;
        emit ContractResumed();
    }
    function ownerWithdraw(address payable _to, uint256 amount) external onlyOwner {
        require(address(this).balance > amount);

        _to.transfer(amount);
        emit OwnerWithdraw(_to, amount);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
    function getUserDepositList(bytes32 _id) public view returns (uint[] memory){
        return getUserDeposit[_id];
    }
}

