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

contract URLPay {
    event Withdrawal(address indexed sender, uint256 amount);
    using SafeMath for uint256;
    address public owner;
    mapping (address => mapping(bytes32 => uint256)) public paidAmount;
    mapping (address => uint256) public balances;
    uint8 public feeRate = 1;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    event PaidForURL(address indexed payer, address indexed receiver, bytes32 urlHash, uint256 amountPaid);
    modifier onlyOwner() {
      require(isOwner());
      _;
    }

    function setFeeRate(uint8 _feeRate) external onlyOwner {
        require(_feeRate < feeRate, "Cannot raise fee rate");
        feeRate = _feeRate;
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function isOwner() public view returns(bool) {
      return msg.sender == owner;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
    function withdraw() external {
        uint256 balance = balances[msg.sender];
        require(balance > 0, "Balance must be greater than zero");

        balances[msg.sender] = 0;
        msg.sender.transfer(balance);

        emit Withdrawal(msg.sender, balance);
    }
    function payForUrl(address _receiver, string _url) external payable {
        uint256 fee = msg.value.mul(feeRate).div(100);

        balances[owner] += fee;
        balances[_receiver] += msg.value - fee;

        emit PaidForURL(msg.sender, _receiver, keccak256(abi.encodePacked(_url)), msg.value);
    }
}

