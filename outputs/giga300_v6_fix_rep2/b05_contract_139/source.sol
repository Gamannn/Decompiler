pragma solidity ^0.4.18;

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

contract InvestSmartContract {
    mapping (address => uint256) public invest;
    mapping (address => uint256) public percentage;
    mapping (address => uint256) public time_stamp;
    address owner;
    uint256 rate = 100;
    uint256 start_time;
    uint256 end_time;
    uint256 payment_delay = 1 days;
    uint256 public count_investors;
    event InvestEvent(address indexed investor, uint256 amount);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function payment_delay() constant returns(uint256)
    {
    	return payment_delay;
    }
    function () payable
    {
        if(msg.value > 0)
        {
            invest();
        }
        else
        {
            withdraw();
        }
    }
    function toBytes32(bytes b) pure internal returns (bytes32 result)
    {
        assembly
        {
            let length := mload(b)
            assert(length < 32)
            mstore(4, b)
            mstore(0, or(shl(264, sub(mload(32), length)), 20))
            mstore(32, 0)
            mstore(add(result, 32), mload(0))
        }
    }
    function pay()
    private
    {
        require(elapsedTime() > 0);
        uint256 amount = this.balance * rate / 100000000;
        percentage[msg.sender] += amount;
        time_stamp[msg.sender] = now;
        msg.sender.transfer(amount);
    }
    function withdraw()
    private
    {
        require(elapsedTime() > 0);
        uint256 amount = this.balance * rate / 100000000;
        percentage[msg.sender] += amount;
        time_stamp[msg.sender] = now;
        msg.sender.transfer(amount);
    }
    function elapsedTime() public view returns(uint256)
    {
        require(time_stamp[msg.sender] <= now);
        uint256 elapsed = now - time_stamp[msg.sender];
        return SafeMath.div(elapsed,payment_delay);
    }
}

