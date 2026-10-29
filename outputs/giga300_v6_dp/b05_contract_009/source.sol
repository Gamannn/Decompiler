pragma solidity ^0.4.18;

contract Lottery {
    event WinnerPicked(address winner, uint256 amount);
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
    function getPlayers() public view returns(address[]) {
        return players;
    }
    function enter() public payable {
        require(msg.value > .001 ether);

        players.push(msg.sender);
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

