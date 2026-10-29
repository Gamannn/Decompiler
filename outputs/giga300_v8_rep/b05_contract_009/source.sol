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
    function getPlayers() public view returns (address[]) {
        return players;
    }
    function enter() public payable {
        require(msg.value > 0.01 ether);

        players.push(msg.sender);
    }
    function pickWinner() public restricted returns(address[]) {

        uint index = uint(block.difficulty + block.timestamp) % players.length;
        winner = players[index];

        winner.transfer(this.balance);

        LogWinnerPaid(winner, this.balance);

        emptyArray(players);
    }
    function emptyArray(address[] storage arr) pure internal {
        delete arr;
    }
}

