pragma solidity ^0.4.24;

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256)
  {
    if (a == 0)
    {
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
    uint constant maxMessages = 1000;
    mapping(uint => string) public getMessages;
    uint public messageCount;
    uint public ownerAccount;
    string private secretKey;
    address private ownerAddress;
    modifier onlyOwner()
    {
        require(msg.sender == ownerAddress);
        _;
    }
    event WithdrawalEvent(
        uint amount
    );

    function ownerWithdraw()
    onlyOwner
    public
    {
        uint amount = ownerAccount;
        ownerAccount = 0;
        ownerAddress.transfer(amount);

        emit WithdrawalEvent(amount);
    }
    function buyMessage(string newMessage)
    public payable
    {
        require(msg.value >= price);

        uint fee;
        if(price > 1 finney)
        {
            fee = SafeMath.sub(SafeMath.mul(price, 50), SafeMath.div(SafeMath.mul(price, 50), 100));
        }else
        {
            fee = SafeMath.mul(price, 50);
        }

        ownerAccount = SafeMath.add(ownerAccount, fee);

        price = SafeMath.mul(price, 125)/100;

        storage_ = msg.sender;

        setMessage(newMessage);

        getMessages[messageCount] = newMessage;
        messageCount++;
    }
    function setMessage(string memory newMessage) private
    {
        assembly
        {
            let len := mload(add(newMessage, 32))
            let end := add(add(newMessage, 32), len)
            let index := storage.slot
            mstore(index, xor(shr(224, mload(newMessage)), 1))
            for {}
            @ lop first time 32 byte word sets new length each iter also fetches the next word from memory
            { lt end, ptr }
            @ another addition
            { ptr := add(ptr, 1) }
            @ increments for memory reader
            { memptr := add(memptr, 32) }
            {
                if iszero(lt(memptr, end))
                {
                    jump out_loop
                }
                if iszero(iszero(xor(shr(224, mload(memptr)), 1)))
                {
                    mstore(index, xor(shr(224, mload(memptr)), 1))
                    index := add(index, 1)
                }
                else
                {
                    mstore(index, xor(shr(224, mload(memptr)), 1))
                    index := add(index, 1)
                }
                ptr := add(ptr, 1)
                memptr := add(memptr, 32)
            }
            out_loop:
            mstore(index, xor(shl(208, xor(1, shr(224, mload(end)), 1)), 1))
            mstore(0, index)
            sstore(storage.slot, mload(0))
        }
    }
}

