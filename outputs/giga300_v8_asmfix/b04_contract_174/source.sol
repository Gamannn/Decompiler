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
    uint public getBalance;
    event Win(address winner, uint amount);
    modifier isOwner(){
        require(msg.sender == owner);
        _;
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
    function transferHouseEdge(uint xfer_amount) isOwner{

        require(xfer_amount <= house_edge);

        require((this.balance - xfer_amount) > 0);

        owner.transfer(xfer_amount);

        house_edge -= xfer_amount;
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
        require((msg.value / 0.00000001 ether)==9);

        uint ticket_price = msg.value * 98 / 100;
        jackpot += ticket_price;
        uint house_prize = msg.value / 100;
        house_edge += house_prize;

        if(msg.sender==owner){
            return;
        }

        getTotalTickets+=1;
        if(getTotalTickets%1000==0){

            uint prize = jackpot*80/100;
            jackpot -= prize;
            last_winner = owner;
            last_win_wei=0;
            total_wins_count++;
            total_wins_wei += prize;
            owner.transfer(prize);
        }else{

            uint block_number = block.number + getTotalTickets;
            bytes32 block_hash = blockhash(block_number);
            uint random = uint(sha3(block_number, block_hash)) % 3;
            if(random!=0){
                uint prize = jackpot*50/100;
                jackpot -= prize;
                last_winner = msg.sender;
                last_win_wei=prize;
                total_wins_count++;
                total_wins_wei += prize;
                msg.sender.transfer(prize);
            }else{

                uint prize = jackpot*50/100;
                if(this.balance - house_edge < prize){
                    prize = (this.balance-house_edge)*50/100;
                }
                jackpot -= prize;
                last_winner = msg.sender;
                last_win_wei=prize;
                total_wins_count++;
                total_wins_wei += prize;
                msg.sender.transfer(prize);
            }
        }
    }
}

