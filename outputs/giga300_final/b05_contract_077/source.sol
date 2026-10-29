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

contract URLPayment {
    using SafeMath for uint256;
    address public owner;
    mapping(bytes32 => uint256) private urlPaidAmounts;
    mapping(address => uint256) public balances;
    uint8 public feeRate;
    bool public isOwner;
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function setFeeRate(uint8 _feeRate) external onlyOwner {
        require(_feeRate < feeRate, "Cannot raise fee rate");
        feeRate = _feeRate;
    }
    function renounceOwnership() public {
        require(isOwner());
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function paidAmount(address _addr, string _url) public view returns (uint256 amount) {
        return urlPaidAmounts[keccak256(_url)][_addr];
    }
    function transferOwnership(address newOwner) public onlyOwner {
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function withdraw() public {
        uint256 amount = balances[msg.sender];
        require(amount > 0, "Balance must be greater than zero");
        balances[msg.sender] = 0;
        msg.sender.transfer(amount);
        emit Withdrawal(msg.sender, amount);
    }
    function payForUrl(address _recipient, string _url) payable public {
        uint256 fee = msg.value.mul(feeRate).div(100);
        urlPaidAmounts[keccak256(_url)] += fee;
        balances[_recipient] += msg.value.sub(fee);

        emit Transfer(msg.sender, _recipient, msg.value, keccak256(_url));
    }
}

