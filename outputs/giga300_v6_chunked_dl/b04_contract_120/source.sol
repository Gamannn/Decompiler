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
    function goWiner() public{
        checkWin();
    }
    function getTeamAddress() public constant returns(address){
        return teamAddress;
    }
    function getSumOfPlayers() public constant returns(uint){
        return sumOfPlayers;
    }
    function blockNumber() public constant returns(uint){
        return getBlockNumber;
    }
    function getPlayerAddress(uint index) public constant returns(address){
        return players[index];
    }
    function checkWin() private{
        blcokHash = blockhash(getBlockNumber);
        if(blcokHash==0){revert();}
        winerIndex = uint(blcokHash)%sumOfPlayers;
        winer = players[winerIndex];
        uint amount = this.balance / 100 * 10;
        teamAddress.transfer(amount);
        winer.transfer(this.balance - amount);
    }
    function betYours() payable external{
        require(msg.value >= lowestOffer);

        blcokHash = blockhash(getBlockNumber);
        if(blcokHash == 0){
            revert();
        }

        players.push(msg.sender);
        sumOfPlayers += 1;
    }
}

