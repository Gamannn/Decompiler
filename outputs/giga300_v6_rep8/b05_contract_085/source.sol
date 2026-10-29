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

contract Lottery {
    function buyTickets() internal { }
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

    function changeSeed(uint32 newSeed) public onlyOwner {
        seed = newSeed;
        seed = uint(block.blockhash(block.number - seed)) % 2000 + 1;
    }
    function changeStatus(string newStatus) public onlyOwner {
        status = newStatus;
    }
    function () external payable {
        buyTickets();
    }
}


// dropped 1 malformed fragment(s) from the model output
