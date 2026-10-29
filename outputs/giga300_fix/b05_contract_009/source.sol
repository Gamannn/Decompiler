pragma solidity ^0.4.18;

contract Lottery {
    address public manager;
    address[] public players;
    address public winner;
    event WinnerPicked(address _winner);
    modifier restricted() {
        require(msg.sender == manager);
        _;
    }

    function getContractBalance() public view returns (uint256) {
        return this.balance;
    }
    function getPlayers() public view returns (address[]) {
        return players;
    }
    function enter() public payable {
        require(msg.value > 0.1 ether);

        players.push(msg.sender);
    }
    function pickWinner() public restricted returns (address[]) {

        uint r = block.difficulty + block.timestamp * players.length;

        address winnerAddress = players[r % players.length];

        winner = winnerAddress;

        winnerAddress.transfer(this.balance);

        WinnerPicked(winner, this.balance - players.length);

        return players;
    }
}

