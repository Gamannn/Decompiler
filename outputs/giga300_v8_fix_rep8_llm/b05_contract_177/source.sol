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
    uint256 private _round = 0;
    uint256 private _startTime = now;
    uint256 private _roundTime = 1 hours;
    address public wallet;
    address public jackpot;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        bet(msg.sender);
    }
    function bet(address beneficiary) private {
        require(msg.value >= _round);

        uint256 currentRound = (_startTime.add(_roundTime.mul(block.number.sub(_startTime.div(_roundTime)))).div(_roundTime));

        uint256 gain = msg.value.mul(20).div(100);
        uint256 fee = msg.value.mul(15).div(100);
        uint256 refFee = msg.value.mul(15).div(100);
        uint256 ref1 = msg.value.mul(15).div(100);
        uint256 ref2 = msg.value.mul(15).div(100);
        uint256 ref3 = msg.value.mul(15).div(100);

        winners[currentRound] = beneficiary;
        balances[currentRound] = balances[currentRound].add(msg.value).sub(gain).sub(fee).sub(refFee);
        balances[currentRound.add(1)] = balances[currentRound.add(1)].add(gain);
        balances[currentRound.add(1)].add(ref1);
        balances[currentRound.add(2)].add(ref2);
        balances[currentRound.add(3)].add(ref3);

        jackpot.transfer(refFee);
        wallet.transfer(fee);
    }
    function getGain(uint256 _round) external {
    	require(_round < (_startTime.sub(now).div(_roundTime)));
    	require(winners[_round] == msg.sender);

    	uint256 gain = balances[_round];
    	balances[_round] = 0;
    	msg.sender.transfer(gain);
    }
    function getRoundBalance(uint256 _round) external view returns (uint256) {
    	return balances[_round];
    }
    function getWinner(uint256 _round) external view returns (address) {
    	if (winners[_round] != address(0)) {
    		return winners[_round];
    	} else {
    		return owner;
    	}
    }
    function claimOwnership() external {
    	require(pendingOwner == msg.sender);
    	emit OwnershipTransferred(owner, pendingOwner);
    	owner = pendingOwner;
    	pendingOwner = address(0);
    }
    function changeRoundTime(uint256 _time) external onlyOwner {
    	_roundTime = _time;
    }
    function getRoundByTime(uint256 time) public view returns (uint256) {
    	return time.sub(_startTime).div(_roundTime);
    }
    function changeStartTime(uint256 start) public onlyOwner {
    	_startTime = start;
    }
    function changeWallet(address _newWallet) public onlyOwner {
    	wallet = _newWallet;
    }
    function getCurrentRound() public view returns (uint256) {
    	return now.sub(_startTime).div(_roundTime);
    }
    function setBet(address _winner) external payable {
    	require(msg.value >= _round);

    	uint256 currentRound = _getRound();
    	balances[currentRound] = balances[currentRound].add(msg.value.sub(_value(0.02 ether)).sub(_value(0.01 ether)).sub(_value(0.01 ether)));
    	winners[currentRound] = _winner;

    	balances[currentRound] = balances[currentRound].add(_value(0.01 ether));

    	jackpot.transfer(_value(0.01 ether));
    	wallet.transfer(_value(0.01 ether));
    }
    function _getRound() internal view returns (uint256) {
    	return _round.add((now.sub(_startTime)) / _roundTime);
    }
    function _value(uint256 _v) internal pure returns (uint256) {
    	return _v.mul(1 ether);
    }
    function changeJackpot(address _jackpot) external onlyOwner {
        jackpot = _jackpot;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        pendingOwner = newOwner;
    }
}

