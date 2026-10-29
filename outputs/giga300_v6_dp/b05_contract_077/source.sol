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

contract PayURL {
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
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    event PayForUrlEvent(address indexed from, address indexed to, uint256 value, uint256 fee, string url);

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
        uint amount = balances[msg.sender];
        require(amount > 0, "Balance must be greater than zero");
        balances[msg.sender] = 0;
        msg.sender.transfer(amount);
        emit Withdrawal(msg.sender, amount);
    }
    function payForUrl(address _addr, string _url) external payable {
        uint256 fee = msg.value.mul(feeRate).div(100);

        balances[owner] += fee;
        balances[_addr] += msg.value.sub(fee);

        emit PayForUrlEvent(msg.sender, _addr, msg.value, fee, _url);
    }
    function getOwner() internal view returns (address) {
        return owner;
    }
}

