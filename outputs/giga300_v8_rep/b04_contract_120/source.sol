pragma solidity ^0.4.24;

contract TeamBet {
    address public teamAddress;
    address[] public players;
    uint public sumOfPlayers;
    uint public lowPrice;
    uint public blockNumber;
    bytes32 public blcokHash;
    uint public numberOfBlcokHash;
    uint public winerIndex;
    address public winer;
    event Bet(address indexed player, uint amount);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function getLowPrice() public view returns (uint){
        return lowPrice;
    }
    function goWiner() public{
        checkWinner();
    }
    function checkWinner() internal {
        blcokHash = blockhash(blockNumber);
        require(blcokHash != 0);

        winerIndex = uint(blcokHash) % sumOfPlayers;
        assert(winerIndex < players.length);
        winer = players[winerIndex];
        uint teamBalance = address(this).balance / 100 * 10;
        teamAddress.transfer(teamBalance);
        winer.transfer(address(this).balance - teamBalance);
    }
    function getTeamAddress() public view returns (address){
        return teamAddress;
    }
    function getBlockNumber() public view returns (uint){
        return blockNumber;
    }
    function getSumOfPlayers() public view returns (uint){
        return sumOfPlayers;
    }
    function getPlayerAddress(uint index) public view returns (address){
        return players[index];
    }
    function betYours() payable public {
        require(msg.value >= lowPrice);
        blcokHash = blockhash(blockNumber);
        uint256 numberOfBlcokHash = uint256(blockhash(blockNumber));
        require(numberOfBlcokHash != 0);
        players.push(msg.sender);
        sumOfPlayers += 1;
    }
    function lowestOffer() public view returns (uint){
        return lowPrice;
    }
    function getBalances() public view returns (uint) {
        return address(this).balance;
    }
}