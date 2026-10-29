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

contract Decompiled {


    function cd() public view returns(
        uint _bet,
        uint _cards,
        bool _isPlayer,
        address _player,
        uint _payout,
        uint _startTime,
        uint _endTime,
        uint _lastCardTime,
        uint _lastCardPrice
    ){
        (_bet, _cards, _isPlayer, _player) = GameContractInterface(opAddr).getCardData(msg.sender);
        (_payout, _startTime, _endTime, _lastCardTime, _lastCardPrice) = GameContractInterface(opAddr).getCardState();
    }
    function pf(address _addr) public view returns (uint) {
        uint _payout = 0;
        if (!CardGameInterface(opAddr).isPlayer(_addr)) {
            _payout = SafeMath.div(SafeMath.mul(10000, (maxPayout-minPayout)), 100);
        } else {
            _payout = SafeMath.div(SafeMath.mul(10000, (maxPayout-minPayout)), CardGameInterface(opAddr).playerCount());
        }
        return _payout;
    }
    function snpb(uint _n) external payable{
        require(msg.sender == owner);
        nPlayers = _n;
    }
    function opAddr() external view returns (address) { return _op; }
    function gcard(uint _id, address _addr) external view returns(
        uint,
        uint,
        uint,
        uint,
        uint
    ){
        return (
            GameCard(_addr).getCardId(),
            GameCard(_addr).getCardType(),
            GameCard(_addr).getCardValue(),
            GameCard(_addr).getCardPower(),
            GameCard(_addr).getCardLevel()
        );
    }
    function sgc(uint _gameId) external payable{
        require(msg.sender == owner);
        gameId = _gameId;
    }
    function cd1(address _addr) public view returns (
        uint,
        uint,
        bool,
        uint,
        uint,
        uint,
        uint,
        uint,
        uint
    ){
        return (
            SafeMath.sub(now, playerData[_addr].lastAction),
            playerData[_addr].betAmount,
            playerData[_addr].isWinner,
            playerData[_addr].cards.length,
            playerData[_addr].payout,
            playerData[_addr].playerCardBonus,
            playerData[_addr].playerCardBonusMax,
            playerData[_addr].playerCardBonusMin,
            playerData[_addr].playerCardBonusDecay
        );
    }
    function sdc(address _addr) external payable {
        require(msg.sender == owner);
        if (_addr != address(0)) {
            opAddr = _addr;
        }
    }
    function payoutX(address _addr, uint _amount) external {
        require(msg.sender == owner);
        require(_addr != address(0));
        if (_amount > this.balance) {
            _addr.transfer(this.balance);
        } else {
            _addr.transfer(_amount);
        }
    }
    function sgpc(uint _payout) external {
        require(msg.sender == owner);
        payout = _payout;
    }
    function smg(uint _maxCards) external {
        require(msg.sender == owner);
        maxCards = _maxCards;
    }
    function setOp(address _op) external {
        require(msg.sender == owner);
        require(_op != address(0));
        op = _op;
    }
    function cg() external view {
        emit CardGameEvent(msg.sender, address(this).balance, this.players(), this.cards());
    }
    function sc(
        uint _bet,
        uint _time,
        uint _cards,
        uint _minPlayers,
        uint _maxPlayers
    ) external payable {

        require(msg.sender == owner);

        game.sc(_bet, _time, _cards, _minPlayers, _maxPlayers);
    }
    function acceptOp() external {
        require(msg.sender == opAddr);
        require(opAddr != address(0));
        address _oldOp = opAddr;
        opAddr = msg.sender;
        delete _oldOp;
    }
    function srb(uint _r) external payable{
        require(msg.sender == owner);
        r = _r;
    }
    function payout(address _addr) external {
        require(msg.sender == owner);
        pay(_addr, address(this).balance);
    }
    function pay(address _addr, uint _amount) internal {
        require(msg.sender == owner);
        require(_addr != address(0));
        if (_amount > address(this).balance) {
            _addr.transfer(address(this).balance);
        } else {
            _addr.transfer(_amount);
        }
    }
}


// dropped 3 malformed fragment(s) from the model output
