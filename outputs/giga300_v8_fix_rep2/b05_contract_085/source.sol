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

contract Lottery {
    uint constant ticketPrice = 0.001 ether;
    address owner;
    uint public tickets;
    uint public round;
    string public status;
    uint public lastWiningTicketNumber;
    address public lastWinner;
    address[5] private lotteryCommittee;
    address[5] private lotteryAuditors;
    address[5] private lotterySupporters;
    address[5] private lotteryPartners;
    address[5] private lotteryFriends;
    uint seed;
    bool isRunning;

    function changeSeed(uint32 _seed) public {
        require(msg.sender == owner);
        seed = _seed;
        seed = uint(blockhash(block.number - seed)) % 2000 + 1;
    }
    function changeStatus(string _status) public {
        require(msg.sender == owner);
        status = _status;
    }
    function buyTickets() payable public {
        require(isRunning);

        uint numberOfTickets = msg.value / ticketPrice;
        require(numberOfTickets > 0 && numberOfTickets < 101);

        uint winningTicketNumber = SafeMath.add(lastWiningTicketNumber, SafeMath.mul(seed, numberOfTickets));

        for (uint i = 0; i < numberOfTickets; i++) {
            lotteryCommittee[i%5] = lotteryCommittee[i%5].add(1);
            lotteryAuditors[i%5] = lotteryAuditors[i%5].add(1);
            lotterySupporters[i%5] = lotterySupporters[i%5].add(1);
            lotteryPartners[i%5] = lotteryPartners[i%5].add(1);
            lotteryFriends[i%5] = lotteryFriends[i%5].add(1);
        }

        lastWiningTicketNumber = winningTicketNumber;

        tickets += numberOfTickets;
        round++;

        if (numberOfTickets == 100) {
            isRunning = false;
        }
    }
    function () payable public {
        buyTickets();
    }
}

