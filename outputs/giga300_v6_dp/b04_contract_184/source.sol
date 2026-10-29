pragma solidity ^0.4.24;

contract Ticket {
    address public owner;
    uint public ticket_price;
    uint public tickets_sold;
    mapping (address => uint) public bought_tickets;
    constructor () public payable{
        owner = msg.sender;
        ticket_price = 0.001 ether;
    }
    function buyTicket() external payable returns (uint){
        require(msg.value == ticket_price);
        bought_tickets[msg.sender] += 1;
        tickets_sold += 1;
        return bought_tickets[msg.sender];
    }
}

contract Jackpot {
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

    function getBalance() constant external returns(uint){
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
    function transferHouseEdge(uint amount) isOwner{
        require(amount <= house_edge);
        require((this.balance - amount) > 0);
        owner.transfer(amount);
        house_edge -= amount;
    }
    function getTotalWins() constant returns (uint){
        return total_wins_wei;
    }
    function startGame() public isOwner{
        game_on = true;
    }
    function getLastWinner() public view returns(address){
        return last_winner;
    }
    function () external payable{
        require(game_on == true);
        Ticket t = Ticket(msg.sender);
        require(t.address != address(0));
        require(msg.value / 0.000000000000000001 ether == 9);

        jackpot += (msg.value * 98) / 100;
        house_edge += (msg.value * 2) / 100;

        if(msg.sender == owner){
            return;
        }

        getTotalTickets += 1;
        if(getTotalTickets % 997 == 0){

            uint win_amount = jackpot * 80 / 100;
            jackpot -= win_amount;
            last_winner = msg.sender;
            last_win_wei = 0;
            total_wins_count += 1;
            total_wins_wei += win_amount;
            msg.sender.transfer(win_amount);
        }else{

            uint block_number = block.number + getTotalTickets;
            bytes32 block_hash = blockhash(block_number);
            uint random_number = uint(keccak256(abi.encodePacked(block_number, block_hash))) % 3;
            if(random_number != 0){
                return;
            }

            uint win_amount = jackpot * 50 / 100;
            if((jackpot - win_amount) < (address(this).balance - jackpot)){
                win_amount = (address(this).balance - jackpot) * 50 / 100;
            }
            jackpot -= win_amount;
            last_winner = msg.sender;
            last_win_wei = win_amount;
            total_wins_count += 1;
            total_wins_wei += win_amount;
            msg.sender.transfer(win_amount);
        }
    }
}

