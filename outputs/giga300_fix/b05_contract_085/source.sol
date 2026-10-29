pragma solidity ^0.4.24;

contract Lottery {
    uint256 constant ticketPrice = 0.001 ether;
    address owner;
    uint256 private seed;
    uint256 public round;
    uint256 public tickets;
    string public status;
    uint256 public lastWiningTicketNumber;
    address public lastWinner;
    address[5] participants;
    address[5] winners;
    uint256 private multiplier;
    bool private isRoundClosed;
    event BuyTickets(address indexed _buyer, uint256 _tickets);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function changeSeed(uint32 _seed) public onlyOwner {
        seed = _seed;
        seed += uint256(blockhash(block.number - seed)) % 2048 + 1;
    }
    function changeStatus(string _status) external onlyOwner {
        status = _status;
    }
    function buyTickets() external payable {

        if (isRoundClosed) {
            closeRound();
        }

        require(!isRoundClosed);

        uint256 _tickets = msg.value / ticketPrice;

        require(_tickets > 0);

        uint256 oldTickets = tickets;

        tickets += _tickets;

        uint256 newMultiplier = getMultiplier();

        if (oldTickets == 0 && newMultiplier != 1) {
            multiplier = newMultiplier;
        } else if (newMultiplier != multiplier) {
            multiplier *= newMultiplier;
        }

        participants.push(msg.sender);

        emit BuyTickets(msg.sender, _tickets);
    }
    function closeRound() private {
        isRoundClosed = true;

        uint256 winningNumber = seed % tickets;

        uint256 index = 0;

        while (winningNumber >= 0) {
            winningNumber -= participants[index].balance / ticketPrice;
            index++;
        }

        index--;

        lastWinner = participants[index];

        lastWiningTicketNumber = tickets - winningNumber;

        winners[0] = lastWinner;

        delete participants;

        round++;

        status = "round closed";

        seed = blockhash(block.number - 1);

        multiplier = 1;

        isRoundClosed = false;
    }
    function getMultiplier() private view returns (uint256) {
        return (this.balance / tickets) / ticketPrice;
    }
    function () external payable {

        if (msg.value >= ticketPrice) {
            buyTickets();
        } else {
            revert();
        }

    }
}

