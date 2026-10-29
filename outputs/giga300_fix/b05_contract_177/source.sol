pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Lottery {
    address public owner;
    address public pendingOwner;
    mapping (uint => address) public winners;
    mapping (uint => uint) public balances;
    uint public getCurrentRound;
    uint private roundTime;
    uint private startTime;
    address public wallet;
    address public jackpot;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        bet();
    }
    function bet() private {
        require(msg.value >= balances[getCurrentRound]);
        uint roundNumber = now.sub(startTime).div(roundTime);
        uint gain = msg.value.mul(SafeMath.div(SafeMath.sub(now, startTime), roundTime)).mul(100).div(100).sub(msg.value.mul(15).div(100));
        uint fee = msg.value.mul(15).div(100);
        uint jackpotFee = msg.value.mul(1).div(100);
        uint walletFee = msg.value.mul(1).div(100);
        balances[roundNumber] += gain;
        balances[getCurrentRound] = SafeMath.add(balances[getCurrentRound], msg.value);
        balances[jackpot] = SafeMath.add(balances[jackpot], jackpotFee);
        wallet.transfer(walletFee);
        jackpot.transfer(jackpotFee);
    }
    function getGain(uint _round) external {

        require(_round < getCurrentRound.sub(startTime).div(roundTime));

        var gain = getRoundBalance(_round);

        require(msg.sender == address(winners[_round]));

        balances[_round] = 0;
        msg.sender.transfer(gain);
    }
    function getRoundBalance(uint _round) public view returns (uint) {
        return balances[_round];
    }
    function getWinner(uint _round) public view returns (address){
        if(winners[_round] != 0x0){
            return winners[_round];
        }else{
            return owner;
        }
    }
    function claimOwnership() public {
        require(msg.sender == pendingOwner);
        OwnershipTransferred(owner, pendingOwner);
        owner = pendingOwner;
        delete pendingOwner;
    }
    function changeRoundTime(uint _roundTime) onlyOwner {
        roundTime = _roundTime;
    }
    function getRoundByTime(uint _time) public view returns (uint) {
        return SafeMath.sub(_time, startTime) / roundTime;
    }
    function changeStartTime(uint _startTime) onlyOwner {
        startTime = _startTime;
    }
    function changeWallet(address _wallet) public onlyOwner {
        wallet = _wallet;
    }
    function setBet(address _winner) payable public {
        require(msg.value >= balances[getCurrentRound]);
        uint winnerPercent = SafeMath.div(SafeMath.mul(msg.value, 15), 100);
        uint housePercent = SafeMath.div(SafeMath.mul(winnerPercent, 15), 100);
        uint jackpotPercent = SafeMath.div(SafeMath.mul(winnerPercent, 15), 100);
        uint walletPercent = SafeMath.div(SafeMath.mul(winnerPercent, 15), 100);

        balances[getCurrentRound] = SafeMath.add(balances[getCurrentRound], msg.value);
        balances[getCurrentRound] = SafeMath.sub(balances[getCurrentRound], SafeMath.add(walletPercent, SafeMath.add(jackpotPercent, SafeMath.add(housePercent, winnerPercent))));

        winners[getCurrentRound] = _winner;

        wallet.transfer(SafeMath.div(walletPercent, 100));
        jackpot.transfer(SafeMath.div(jackpotPercent, 100));
    }
    function changeJackpot(address _jackpot) onlyOwner external {
        jackpot = _jackpot;
    }
    function transferOwnership(address newOwner) onlyOwner {
        pendingOwner = newOwner;
    }
}

