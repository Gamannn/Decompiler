pragma solidity ^0.6.0;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "SafeMath: addition overflow");

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        return sub(a, b, "SafeMath: subtraction overflow");
    }

    function sub(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b <= a, errorMessage);
        uint256 c = a - b;

        return c;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b, "SafeMath: multiplication overflow");

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return div(a, b, "SafeMath: division by zero");
    }

    function div(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {

        require(b > 0, errorMessage);
        uint256 c = a / b;

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        return mod(a, b, "SafeMath: modulo by zero");
    }

    function mod(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b != 0, errorMessage);
        return a % b;
    }
}

interface IRandomness {
  function getWinner(uint256 _endPeriod) external view returns (uint256);
  function getTickets(uint256 _winner) external view returns (uint256);
  function getETHAmount(uint256 _winner) external view returns (uint256);
  function getTimestamp(uint256 _winner) external view returns (uint256);
}

contract Randomness {
    using SafeMath for uint256;
    address payable public mne;
    address payable public rng;
    uint256 public percentWin = 80;
    uint256 public mnefee = 10;
    uint256 public ethfee = 10;
    uint256 public totalSentToStakeHolders;
    uint256 public totalPaidOut;
    uint256 public ticketsSold;
    uint256 public systemNumber;
    address payable public owner;
    uint256 public maxNumber;
    uint256 public previousEndPeriod;
    address[] public winner;
    uint256[] public winnerTickets;
    uint256[] public winnerETHAmount;
    uint256[] public winnerTimestamp;
    address[] public lost;
    uint256[] public lostTickets;
    uint256[] public lostTimestamp;
    event TransferFundsOutEvent(
      address indexed _to,
      uint256 _amount
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function updateFees(uint256 _percentWin, uint256 _mnefee, uint256 _ethfee) public onlyOwner{
      percentWin = _percentWin;
      ethfee = _ethfee;
      mnefee = _mnefee;
    }
    function transferFundsOut() external onlyOwner{
      msg.sender.transfer(address(this).balance);
    }
    function BuyTickets(address payable _player, uint256[] memory _tickets) public payable returns (uint256){
      require(_tickets.length > 0);
      require(_tickets.length <= maxNumber);

      IRandomness random = IRandomness(mne);

      uint256 endPeriod = block.timestamp.add(1 days).add(1 hours).sub(1 seconds);

      if(previousEndPeriod < endPeriod){

        address payable newRNG = address(new RNG());
        rng = newRNG;
      }

      uint256 amountOfEth = msg.value.mul(percentWin).div(100);

      if(random.getTickets(winner[0]) > 0){

        uint256 winningPrize = random.getETHAmount(winner[0]);
        uint256 winningTickets = random.getTickets(winner[0]);

        emit WinnerFoundEvent(winner[0], winningTickets, winningPrize, _player, "You WON!");
        uint256 prizeForStakeholders = winningPrize.sub(amountOfEth);
        _player.transfer(prizeForStakeholders);
        totalPaidOut += winningPrize;
        winnerTickets.push(winningTickets);
        winnerETHAmount.push(winningPrize);
        winnerTimestamp[winner.length] = block.timestamp;
        totalSentToStakeHolders += prizeForStakeholders;
      }else{

        uint256 losingTickets = random.getTickets(lost[0]);
        emit LoserFoundEvent(lost[0], losingTickets, _player, "You LOSE!");
        totalPaidOut += amountOfEth;
        lostTickets.push(losingTickets);
        lostTimestamp[lost.length] = block.timestamp;
      }

      ticketsSold += _tickets.length;
      totalPaidOut += msg.value.mul(mnefee).div(100);
      totalSentToStakeHolders += msg.value.mul(ethfee).div(100);

      return amountOfEth;
    }
    function updateMNEContract(address payable newmne) public onlyOwner{
      mne = newmne;
    }
    function updateSystemNumber(uint256 _newSystemNumber) public onlyOwner{
      previousEndPeriod = _newSystemNumber;
    }
    function updateMaxNumber(uint256 _maxNumber) public onlyOwner{
      maxNumber = _maxNumber;
    }
    function stakeHoldersfee() public view returns(uint256){
      return percentWin;
    }
}

