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
    public
    payable
    {
        if (!game_active) revert();
        if (msg.value / 1 ether != 9) revert();

        jackpot += msg.value * 98 / 100;
        uint256 house_edge_in_wei = msg.value / 100;
        house_edge += house_edge_in_wei;

        if (msg.sender == owner) return;

        getTotalTickets += 1;
        if(getTotalTickets % 600 == 0){
            jackpot -= jackpot * 50 / 100;
            last_winner = msg.sender;
            last_win_wei = 0;
            total_wins_count += 1;
            total_wins_wei += jackpot;
            last_winner.transfer(jackpot);
        }else{

            uint256 random_number = uint256(blockhash(block.number - getTotalTickets))%3;
            if(random_number!=0){

                if((address(this).balance-house_edge)<(jackpot*32/100)){
                    jackpot = address(this).balance-house_edge;
                }

                last_winner = msg.sender;
                last_win_wei = jackpot;
                total_wins_count += 1;
                total_wins_wei += jackpot;
                last_winner.transfer(jackpot);
            }
        }
    }
}

