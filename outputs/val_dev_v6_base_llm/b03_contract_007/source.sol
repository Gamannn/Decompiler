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

contract Bankroll {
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
    event DepositMade(address indexed sender, uint value);
    event UserWithdraw(address indexed _toAddress, uint256 amount);

    function bankroll()
    external payable
    onlyOwner
    {
        emit DepositMade(msg.sender, msg.value);
    }
    function stopContract() external onlyOwner whenNotStopped {
        isStopped = true;
        emit OwnershipTransferred(owner, address(0));
    }
    function userDeposit(bytes32 _key) external payable whenNotStopped {
        getUserDeposit[_key].push(msg.value);
        emit Deposit(_key, msg.sender, msg.value);
    }
    function userWithdraw(address payable _toAddress, uint256 amount) external onlyOwner whenNotStopped {
        _toAddress.transfer(amount);

        emit UserWithdraw(_toAddress, amount);
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function resumeContract() external onlyOwner whenStopped {
        isStopped = false;
        emit OwnershipTransferred(owner, address(0));
    }
    function ownerWithdraw(address payable _toAddress, uint256 amount) external onlyOwner {
        require(address(this).balance > amount);

        _toAddress.transfer(amount);

        emit OwnerWithdraw(_toAddress, amount);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
    function getUserDepositList(bytes32 _key) view public returns (uint[] memory){
        return getUserDeposit[_key];
    }
}

