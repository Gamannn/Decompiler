pragma solidity 0.5.4;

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

contract DailyLucky {
    using SafeMath for uint;
    address public owner;
    address public pendingOwner;
    mapping(uint => address) public winners;
    mapping(uint => uint) public balances;
    uint bet = 0.001 ether;
    uint startTime = 1551700800;
    uint roundTime = 3600;
    address payable public wallet;
    address payable public jackpot;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyPendingOwner() {
        require(msg.sender == pendingOwner);
        _;
    }

    function () external payable {
        setBet(msg.sender);
    }
    function getGain(uint _round) public {
     require(_round < now.sub(startTime).div(roundTime));
        require(msg.sender == getWinner(_round));

    	uint gain = balances[_round];
    	balances[_round] = 0;

        address(msg.sender).transfer(gain);
    }
    function getRoundBalance(uint _round) public view returns (uint) {
        return balances[_round];
    }
    function getWinner(uint _round) public view returns (address) {
        if (winners[_round] != address(0)) return winners[_round];
        else return owner;
    }
    function claimOwnership() onlyPendingOwner public {
        emit OwnershipTransferred(owner, pendingOwner);
        owner = pendingOwner;
        pendingOwner = address(0);
    }
    function changeRoundTime(uint _time) onlyOwner public {
        roundTime = _time;
    }
    function getRoundByTime(uint _time) public view returns (uint) {
        return _time.sub(startTime).div(roundTime);
    }
    function changeStartTime(uint _time) onlyOwner public {
        startTime = _time;
    }
    function changeWallet(address payable _wallet) onlyOwner public {
        wallet = _wallet;
    }
    function getCurrentRound() public view returns (uint) {
        return now.sub(startTime).div(roundTime);
    }
    function setBet(address _player) public payable {
        require(msg.value >= bet);

        uint currentRound = now.sub(startTime).div(roundTime);

        uint amount = msg.value;
        uint toWallet = amount.mul(20).div(100);
        uint toNextRound = amount.mul(15).div(100);
        uint toSuperJackpot = amount.mul(15).div(100);

        winners[currentRound] = _player;

        balances[currentRound] = balances[currentRound].add(amount).sub(toWallet).sub(toNextRound).sub(toSuperJackpot);
        balances[currentRound.add(1)] = balances[currentRound.add(1)].add(toNextRound);

        jackpot.transfer(toSuperJackpot);
        wallet.transfer(toWallet);
    }
    function changeJackpot(address payable _jackpot) onlyOwner public {
        jackpot = _jackpot;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        pendingOwner = newOwner;
    }
}

