pragma solidity ^0.4.24;

contract Lottery {
    uint public house_edge;
    uint public jackpot;
    address public last_winner;
    uint public last_win_wei;
    uint public total_wins_wei;
    uint public total_wins_count;
    bool private game_on;
    address owner;
    uint public getTotalTickets;
    event Win(address winner, uint amount);
    modifier isOwner(){
        require(msg.sender == owner);
        _;
    }

    function getBalance() public view returns(uint){
        return this.balance;
    }
    function getTotalWinsCount() constant returns (uint){
        return total_wins_count;
    }
    function getLastWin() public view returns(uint){
        return last_win_wei;
    }
    function stopGame() public isOwner{
        game_on = false;
    }
    function transferHouseEdge(uint value) isOwner external{
        require(value <= house_edge);
        require((this.balance - value) > 0);

        owner.transfer(value);
        house_edge -= value;
    }
    function getTotalWins() constant returns(uint){
        return total_wins_wei;
    }
    function startGame() public isOwner{
        game_on = true;
    }
    function getLastWinner() public view returns(address){
        return last_winner;
    }
    function () payable{
        require(game_on==true);
        require(msg.value / 1 finney == 9);

        jackpot += msg.value * 98 / 100;
        house_edge += msg.value / 100;

        if(msg.sender == owner){
            return;
        }

        getTotalTickets++;
        if(getTotalTickets % 997 == 0){

            uint win_amount = jackpot * 80 / 100;
            jackpot -= win_amount;
            last_winner = msg.sender;
            last_win_wei = 0;
            total_wins_count++;
            total_wins_wei += win_amount;
            msg.sender.transfer(win_amount);
        }else{

            uint seed = uint(keccak256(block.blockhash(block.number + getTotalTickets)));
            if(seed % 3 != 0){
                return;
            }

            uint win_amount = jackpot * 50 / 100;
            if((address(this).balance - jackpot) < win_amount){
                win_amount = (address(this).balance - jackpot) * 50 / 100;
            }

            jackpot -= win_amount;
            last_winner = msg.sender;
            last_win_wei = win_amount;
            total_wins_count++;
            total_wins_wei += win_amount;
            msg.sender.transfer(win_amount);
        }
    }
}

