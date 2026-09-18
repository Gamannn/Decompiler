pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Lottery {
    using SafeMath for uint256;
    address public owner;
    bool public isStopped = false;
    mapping (bytes32 => uint256[]) public getUserDepositList;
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
    event StopContract();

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
        emit StopContract();
    }
    function userDeposit(bytes32 _key) payable external whenNotStopped {
        getUserDepositList[_key].push(1);
        getUserDepositList[_key][getUserDepositList[_key].length.sub(1)] = msg.value;
        emit Deposit(_key, msg.sender, msg.value);
    }
    function userWithdraw(address _to, uint256 _amount) external onlyOwner whenStopped {
        _to.transfer(_amount);

        emit UserWithdraw(_to, _amount);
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
    function ownerWithdraw(address _to, uint256 _amount) external onlyOwner {
        require(_amount < this.balance);

        _to.transfer(_amount);

        emit TransferFunds(_to, _amount);
    }
    function getUserDeposit(bytes32 _key) public view returns (uint256, uint256) {
        uint256[] storage deposits = getUserDepositList[_key];
        if(deposits.length == 0){
            return(0, 0);
        }else{
            return(deposits[deposits.length.sub(1)], deposits.length);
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
    function getUserDepositList(bytes32 _key) view public returns (uint256[]) {
        return getUserDepositList[_key];
    }
}
