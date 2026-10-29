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

contract MessageStorage {
    address public storage_;
    uint public price;
    mapping(uint => string) public getMessages;
    uint public messageCount;
    uint public ownerAccount;
    string private _storage;
    address private _owner;
    event LogBuyMessage(address indexed sender, uint value);
    modifier onlyOwner { if (msg.sender != _owner) revert(); _; }

    function ownerWithdraw() public onlyOwner {
        uint amount = ownerAccount;
        ownerAccount = 0;
        _owner.transfer(amount);
        LogBuyMessage(_owner, amount);
    }
    function buyMessage(string memory message) payable public {
      require(msg.value >= price);

      if(price > 1 finney){
        uint fee = SafeMath.sub(SafeMath.mul(price, 50), SafeMath.div(SafeMath.mul(price, 100), 100));
        ownerAccount = SafeMath.add(ownerAccount, fee);
        if(!storage_.call.value(fee)(bytes(message))) revert();
      }

      price = SafeMath.sub(price, SafeMath.div(price, 100));

      storage_ = msg.sender;
      _set(keccak256(abi.encodePacked(message)), message);
      getMessages[messageCount] = message;
      messageCount += 1;
    }
    function _set(bytes32 key, string memory value) internal {
      assembly {
        sstore(key, value)
      }
    }
}