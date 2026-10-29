pragma solidity ^0.4.24;

contract Lottery {
    uint256 public house_edge;
    uint256 public jackpot;
    address public last_winner;
    uint256 public last_win_wei;
    uint256 public total_wins_wei;
    uint256 public total_wins_count;
    bool game_active;
    address owner;
    uint256 public getTotalTickets;
    event Win(address winner, uint256 winnings);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function getBalance()
    public view returns (uint256)
    {
        return this.balance;
    }
    function getTotalWinsCount() public view returns (uint256)
    {
        return total_wins_count;
    }
    function getLastWin()
    public view returns (uint256)
    {
        return last_win_wei;
    }
    function stopGame()
    public
    onlyOwner
    {
        game_active = false;
    }
    function transferHouseEdge(uint256 amountWei)
    public
    onlyOwner
    {
        require(amountWei <= house_edge);

        require((this.balance - amountWei) > 0);

        owner.transfer(amountWei);

        house_edge -= amountWei;
    }
    function getTotalWins()
    public view returns (uint256)
    {
        return total_wins_wei;
    }
    function startGame()
    public
    onlyOwner
    {
        game_active = true;
    }
    function getLastWinner()
    public view returns (address)
    {
        return last_winner;
    }
    function ()
    public payable
    {
        if (!game_active)
        {
            revert();
        }

        address caller = msg.sender;

        require(address(caller).balance > 0);

        uint256 ticket_price = 0.000000000000000001 ether;
        require(ticket_price == msg.value);

        jackpot += msg.value * 98 / 100;
        house_edge += msg.value / 100;

        if (caller == owner)
        {
            return;
        }

        getTotalTickets += 1;
        if (getTotalTickets % 600 == 0)
        {
            jackpot -= jackpot * 50 / 100;
            last_winner = caller;
            total_wins_count += 1;
            total_wins_wei += jackpot;
            last_win_wei = 0;
            last_winner.transfer(jackpot);
        }
        else
        {
            uint256 winning_number = uint256(blockhash(block.number + getTotalTickets)) % 3;
            if (winning_number != 0)
            {
                return;
            }

            uint256 win_amount = jackpot - jackpot * 50 / 100;
            if ((address(this).balance - jackpot) < win_amount)
            {
                win_amount = (address(this).balance - jackpot) * 50 / 100;
            }

            jackpot -= win_amount;
            last_winner = caller;
            last_win_wei = win_amount;
            total_wins_count += 1;
            total_wins_wei += win_amount;
            last_winner.transfer(win_amount);
        }
    }
}
