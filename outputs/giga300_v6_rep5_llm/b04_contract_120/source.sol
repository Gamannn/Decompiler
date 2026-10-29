pragma solidity ^0.4.18;

contract Team {
    address public teamAddress;
    address[] public players;
    uint public sumOfPlayers;
    uint public lowestOffer;
    uint public getBlockNumber;
    bytes32 public blcokHash;
    uint public numberOfBlcokHash;
    uint public winerIndex;
    address public winer;
    event Bet(address indexed player, uint value);
    modifier onlyOwner(){
        require(msg.sender == teamAddress);
        _;
    }

    function getLowPrice() public constant returns(uint){
        return lowestOffer;
    }
    function goWiner() external{
        setBlockHash();
    }
    function setBlockHash() internal{
        blcokHash = blockhash(getBlockNumber);
        numberOfBlcokHash = uint(blcokHash); // Convert bytes32 to uint256
        require(blcokHash != 0);
        winerIndex = uint(blcokHash) % sumOfPlayers;
        assert(winerIndex < players.length);
        winer = players[winerIndex];
        uint amount = this.balance / 100 * 10;
        teamAddress.transfer(amount);
        winer.transfer(this.balance - amount);
    }
    function getTeamAddress() external view returns(address){
        return teamAddress;
    }
    function getSumOfPlayers() external view returns(uint){
        return sumOfPlayers;
    }
    function blockNumber() external view returns(uint){
        return getBlockNumber;
    }
    function getPlayerAddress(uint index) external view returns(address){
        return players[index];
    }
    function betYours() payable external{
        require(msg.value >= lowestOffer);

        blcokHash = blockhash(getBlockNumber);
        uint256 numberOfBlcokHash = uint256(blcokHash);
        require(numberOfBlcokHash != 0);
        players.push(msg.sender);
        sumOfPlayers += 1;
    }
    function getBalances() external view returns(uint){
        return this.balance;
    }
}