pragma solidity ^0.4.18;

contract Lottery {
    address owner;
    uint constant ticketPrice = 0.001 ether;
    uint public tickets;
    uint public round;
    string public status;
    uint public lastWiningTicketNumber;
    address public lastWinner;
    address player1;
    address player2;
    address player3;
    address player4;
    address player5;
    uint seed;
    bool isClosed;
    event TicketBought(address indexed buyer, uint ticketNumber);
    event WinnerFound(address winner, uint ticketNumber);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function changeSeed(uint32 newSeed) external onlyOwner {
        seed = newSeed;
        seed += uint(block.blockhash(block.number - seed)) % 2000 + 1;
    }
}

