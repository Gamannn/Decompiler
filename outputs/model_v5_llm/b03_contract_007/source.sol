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
    bool public isStopped;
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
    event UserWithdraw(address indexed _toAddress, uint256 _amount);

    function bankroll() payable public onlyOwner {
        emit OwnershipTransferred(msg.sender, address(this));
    }
    function stopContract() external onlyOwner {
        require(!isStopped);
        isStopped = true;
        emit OwnershipTransferred(owner, address(0));
    }
    function userDeposit(bytes32 _depositName) payable public {
        require(!isStopped);

        getUserDepositList[_depositName].push(msg.value);
    }
    function userWithdraw(address _toAddress, uint256 _amount) external onlyOwner {
        require(!isStopped);
        _toAddress.transfer(_amount);

        emit UserWithdraw(_toAddress, _amount);
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function resumeContract() external onlyOwner {
        require(isStopped);
        isStopped = false;
        emit OwnershipTransferred(owner, address(0));
    }
    function ownerWithdraw(address _toAddress, uint256 _amount) external onlyOwner {
        require(address(this).balance > _amount);

        _toAddress.transfer(_amount);

        emit OwnershipTransferred(owner, _toAddress);
    }
    function getUserDeposit(bytes32 _id) public view returns (uint256, uint256) {
        if(getUserDepositList[_id].length == 0){
            return (0,0);
        }else{
            uint256 value = getUserDepositList[_id][getUserDepositList[_id].length.sub(1)];
            return (value,0); // Change here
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