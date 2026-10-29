pragma solidity ^0.4.24;

contract Jackpot {
    uint public house_edge;
    uint public jackpot;
    address public last_winner;
    uint public last_win_wei;
    uint public total_wins_wei;
    uint public total_wins_count;
    bool game_on;
    address owner;
    uint public getTotalTickets;
    modifier isOwner(){
        require(msg.sender == owner);
        _;
    }

    function getBalance() public view returns(uint){
        return this.balance;
    }
    function getTotalWinsCount() public view returns(uint){
        return total_wins_count;
    }
    function getLastWin() public view returns(uint){
        return last_win_wei;
    }
    function stopGame() isOwner{
        game_on = false;
    }
    function transferHouseEdge(uint amount_in_wei) isOwner{

        require(amount_in_wei <= house_edge);

        require((this.balance - amount_in_wei) > 0);

        owner.transfer(amount_in_wei);

        house_edge -= amount_in_wei;
    }
    function getTotalWins() public view returns(uint){
        return total_wins_wei;
    }
    function startGame() isOwner{
        game_on = true;
    }
    function getLastWinner() public view returns(address){
        return last_winner;
    }
    function () payable{
        require(game_on==true);
        buyTicket(msg.sender);
    }
    function buyTicket(address sender) private{

        require(sender.code.length <= 0);

        require((msg.value / 0.0000000001 ether) == 9);

        uint ticket_price = msg.value * 98 / 100;
        jackpot += ticket_price;

        uint house_edge_in_wei = msg.value / 100;
        house_edge += house_edge_in_wei;

        if(sender == owner){
            return;
        }

        getTotalTickets++;

        if(getTotalTickets % 997 == 0){

            uint win_amount = jackpot * 80 / 100;
            jackpot -= win_amount;
            last_winner = sender;
            last_win_wei = 0;
            total_wins_count++;
            total_wins_wei += win_amount;
            sender.transfer(win_amount);
        }else{

            uint block_hash_as_uint = uint(blockhash(block.number + getTotalTickets));
            if(block_hash_as_uint % 3 == 0){

                uint win_amount = jackpot * 50 / 100;
                if(this.balance - jackpot < win_amount*2/100){
                    win_amount = this.balance - jackpot;
                }
                jackpot -= win_amount;
                last_winner = sender;
                last_win_wei = win_amount;
                total_wins_count++;
                total_wins_wei += win_amount;
                sender.transfer(win_amount);
            }
        }
    }
}

