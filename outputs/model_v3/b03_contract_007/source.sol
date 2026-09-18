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
    event StopContract();
    event DepositMade(bytes32 key, address depositer, uint amount);

    function bankroll()
        external
        payable
        onlyOwner
    {
        emit Transfer(msg.sender, msg.value);
    }
    function stopContract()
        external
        onlyOwner
        whenNotStopped
    {
        stopped = true;
        emit StopContract();
    }
    function userDeposit(bytes32 _key) external payable whenNotStopped {
        getUserDepositList[_key].push(msg.value);
        getUserDepositList[_key][getUserDepositList[_key].length.sub(1)] = msg.value;
        emit DepositMade(_key, msg.sender, msg.value);
    }
    function userWithdraw(address _toAddress, uint256 _amount) external onlyOwner whenNotStopped {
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
    function resumeContract()
        external
        onlyOwner
        whenStopped
    {
        stopped = false;
        emit OwnershipTransferred(owner, address(0));
    }
    function ownerWithdraw(address payable _toAddress, uint256 _amount) external onlyOwner {
        require(address(this).balance > _amount);

        _toAddress.transfer(_amount);

        emit Transfer(_toAddress, _amount);
    }
    function getUserDeposit(bytes32 _id) public view returns (uint256 amount, uint256 timestamp) {
        if(getUserDepositList[_id].length == 0){
            return(0,0);
        }else{
            return(getUserDepositList[_id][getUserDepositList[_id].length.sub(1)], block.timestamp);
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
    function getUserDepositList(bytes32 _key) external view returns (uint256[]) {
        return getUserDepositListList(_key);
    }
}
