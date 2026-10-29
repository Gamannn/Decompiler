pragma solidity ^0.4.18;

contract Lottery {
    address public manager;
    address[] public players;
    address public winner;
    modifier restricted() {
        require(msg.sender == manager);
        _;
    }

    function getContractBalance() public view returns (uint) {
        return this.balance;
    }
    function pickWinner() public restricted returns(address[]) {
        uint r = block.difficulty + now;
        address winnerAddress;
        if(players.length > 0){
            winnerAddress = players[r % players.length];
        }

        winner = winnerAddress;
        winner.transfer(this.balance);

        WinnerPicked(winner, this.balance);

        reset();
        return players;
    }
    function reset() private{
        delete players;
    }
}

