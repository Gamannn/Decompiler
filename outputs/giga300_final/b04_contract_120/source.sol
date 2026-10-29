pragma solidity ^0.4.24;

contract TeamBet {
    address public getTeamAddress;
    address[] public players;
    uint public sumOfPlayers;
    uint public lowestOffer;
    uint public blockNumber;
    bytes32 public blcokHash;
    uint public numberOfBlcokHash;
    uint public winerIndex;
    address public winer;
    event Bet(address indexed player, uint value);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function getLowPrice() public view returns (uint) {
        return lowestOffer;
    }
    function goWiner() public {

        setBlockhash();
        chooseWinner();
    }
    function setBlockhash() internal {

        blcokHash = blockhash(lowestOffer);
        numberOfBlcokHash = blcokHash;
        require(blcokHash != 0);
        winerIndex = uint(numberOfBlcokHash) % sumOfPlayers;
        assert(winerIndex < players.length);

        winer = players[winerIndex];
        getTeamAddress.transfer(address(this).balance / 100);
        winer.transfer(address(this).balance);
    }
    function teamAddress() public view returns (address) {
        return getTeamAddress;
    }
    function getBlockNumber() public view returns (uint) {
        return blockNumber;
    }
    function getSumOfPlayers() public view returns (uint) {
        return sumOfPlayers;
    }
    function getPlayerAddress(uint index) public view returns (address) {
        return players[index];
    }
    function betYours()
    public payable isHuman {

        require(msg.value >= lowestOffer);

        blcokHash = blockhash(blockNumber);
        if(blcokHash==0){
            revert();
        }

        players.push(msg.sender);
        sumOfPlayers += 1;
        players[sumOfPlayers] = msg.sender;
    }
    function getBalances() public view returns (uint) {
        return address(this).balance;
    }
}

