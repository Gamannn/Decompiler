pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract BetContract {
    using SafeMath for uint256;
    address public owner;
    address public pendingOwner;
    mapping(uint256 => address) public winners;
    mapping(uint256 => uint256) public balances;
    uint256 public getCurrentRound;
    uint256 public roundTime;
    uint256 public startTime;
    address public wallet;
    address public jackpot;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyPendingOwner() {
      require(msg.sender == pendingOwner);
      _;
    }

    function () external payable{
        bet(msg.sender);
    }
    function bet(address _winner) internal{

        require(msg.value >= getCurrentRound);

        uint256 currentRound = now.sub(startTime).div(roundTime);

        uint256 gain = msg.value.mul(20).div(100);
        uint256 fee = msg.value.mul(15).div(100);
        uint256 winFee = msg.value.mul(15).div(100);
        uint256 jackFee = msg.value.mul(15).div(100);

        balances[currentRound] = balances[currentRound].add(msg.value);

        balances[currentRound] = balances[currentRound].sub(gain.add(fee));

        balances[getCurrentRound] = balances[getCurrentRound].add(gain);

        balances[getCurrentRound] = balances[getCurrentRound].add(winFee);

        balances[getCurrentRound] = balances[getCurrentRound].add(jackFee);

        winners[currentRound] = _winner;

        wallet.transfer(winFee);

        jackpot.transfer(jackFee);
    }
    function getGain(uint256 _round) public {
        require(_round < getCurrentRound.sub(1).div(roundTime).sub(startTime.div(1 hours)));
        require(winners[_round] == msg.sender);

        uint256 amount = balances[_round];
        balances[_round] = 0;
        msg.sender.transfer(amount);
    }
    function getRoundBalance(uint256 _round) public view returns (uint256){
        return balances[_round];
    }
    function getWinner(uint256 _round) public view returns (address){
        if(winners[_round] != address(0)){
            return winners[_round];
        }else{
            return owner;
        }
    }
    function claimOwnership() onlyPendingOwner public {
      emit OwnershipTransferred(owner, pendingOwner);
      owner = pendingOwner;
      pendingOwner = address(0);
    }
    function changeRoundTime(uint256 _time) onlyOwner public {
        roundTime = _time;
    }
    function getRoundByTime(uint256 _time) view public returns (uint256){
        return (_time.sub(startTime)).div(roundTime);
    }
    function changeStartTime(uint256 _time) onlyOwner public {
        startTime = _time;
    }
    function changeWallet(address _wallet) onlyOwner public {
        wallet = _wallet;
    }
    function setBet(address _winner) payable public {
        require(msg.value >= getCurrentRound);
        uint256 currentRound = now.sub(startTime).div(roundTime);
        uint256 gain = msg.value.mul(20).div(100);
        uint256 fee = msg.value.mul(15).div(100);
        uint256 jackpotFee = msg.value.mul(15).div(100);
        uint256 walletFee = msg.value.mul(15).div(100);

        winners[currentRound] = _winner;
        balances[currentRound] = balances[currentRound].add(msg.value).sub(gain).sub(fee).sub(jackpotFee).sub(walletFee);
        balances[getCurrentRound().add(1)] = balances[getCurrentRound().add(1)].add(gain);
        balances[jackpot] = balances[jackpot].add(fee);
        balances[wallet] = balances[wallet].add(jackpotFee);
        wallet.transfer(walletFee);
        jackpot.transfer(jackpotFee);
    }
    function changeJackpot(address _jackpot) onlyOwner public {
        jackpot = _jackpot;
    }
    function transferOwnership(address newOwner) onlyOwner public {
      pendingOwner = newOwner;
    }
}

