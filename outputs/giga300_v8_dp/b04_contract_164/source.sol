pragma solidity ^0.6.0;

interface RANDBIT{
    function getWinner(uint256 _numOfWinners,uint256 _maxNum,uint256 _seed) external view returns(address[] memory,uint256[] memory);
}

contract Randomness {
    uint256;
    address payable public mne;
    RANDBIT public rng;
    uint256 public stakeHoldersfee=10;
    uint256 public percentWin=10;
    uint256 public mnefee=10;
    uint256 public ethfee=10;
    uint256 public totalPaidOut=0;
    uint256 public totalSentToStakeHolders=0;
    uint256 public ticketsSold=0;
    address[] public winner;
    uint256[] public winnerTickets;
    uint256[] public winnerETHAmount;
    uint256[] public winnerTimestamp;
    address[] public lost;
    uint256[] public lostTickets;
    uint256[] public lostTimestamp;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );
    modifier onlyOwner(){
        require(msg.sender==mne);
        _;
    }

    function updateFees(uint256 _stakeHoldersfee,uint256 _mnefee,uint256 _ethfee) public onlyOwner{
        stakeHoldersfee=_stakeHoldersfee;
        mnefee=_mnefee;
        ethfee=_ethfee;
    }
    function transferFundsOut() public onlyOwner{
        msg.sender.transfer(address(this).balance);
    }
    function maxNumber() public view returns(uint256){
        return(ticketsSold);
    }
    function BuyTickets(address payable _winner,address[] calldata _tickets) public payable virtual override returns(uint256){
        require(msg.sender==mne);
        if(block.timestamp>previousEndPeriod()){
            RANDBIT newRNG = new RANDBIT();
            rng=newRNG;
        }

        uint256 numOfTickets=_tickets.length;
        require(numOfTickets>0);

        uint256 seed=uint256(keccak256(abi.encodePacked(block.difficulty, block.timestamp, block.number)));
        (address[] memory winners,uint256[] memory ticketNumbers)=rng.getWinner(numOfTickets,maxNumber(),seed);

        uint256 ethValue=msg.value;
        uint256 winShare=(ethValue*percentWin)/100;
        uint256 stakeHolderShare=(winShare-(stakeHoldersfee*(winShare/100)));

        if(winShares!=0){

            emit Transfer(address(this),msg.sender,winShares);
            address payable payWinner=payable(_winner);
            payWinner.transfer(stakeHolderShare);
            totalPaidOut+=stakeHolderShare;
        }else{

            lost.push(payable(_winner));
            lostTickets.push(ticketNumbers[0]);
            lostTimestamp.push(block.timestamp);
            emit Transfer(address(this),msg.sender,ticketNumbers[0]);
        }

        ticketsSold+=ticketNumbers[0];
        uint256 mneFee=(ethValue*mnefee)/100;
        require(mneFee>=((ethValue*ethfee)/100),"Not enough ETH.");
        mne.transfer(mneFee);
        totalSentToStakeHolders+=(mneFee-(mneFee/100));

        return ticketNumbers[0];
    }
    function owner() public view returns(address){
        return(mne);
    }
    function systemNumber() public view returns(uint256){
        return(ticketsSold);
    }
    function updateMNEContract(address newMneAddress) public onlyOwner{
        mne=newMneAddress;
    }
    function updateSystemNumber(uint256 newSystemNumber) public onlyOwner{
        ticketsSold=newSystemNumber;
    }
    function updateMaxNumber(uint256 newMaxNumber) public onlyOwner{
        maxNumber=newMaxNumber;
    }
    function previousEndPeriod() public view returns(uint256){
        return(previousEndPeriod);
    }
}

