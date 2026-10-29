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

contract GameCard {
    function random() external view returns (uint256);
    function card(uint256 seed) external view returns (
        uint256 value,
        uint256 suit
    );
}

contract Decompiled {
    uint256 public GameContractInterface;
    function betStep() internal { }
    event onCardGameAcceptBet(address);
    function betMin() internal { }
    uint256 public cardDeck;
    uint256 public ROYALTY_AMOUNT;
    uint256 public CardLogic;
    address public owner;


    function cd()
    public
    view
    returns (
        uint256,
        uint256,
        bool,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    )
    {
        return CardLogic.cd(
            msg.sender,
            address(this),
            address(0x9196BDD5),
            address(0x294BBc09),
            address(0x4080277F),
            address(0x8671EF4D)
        );
    }
    function opAddr()
        external
        view
        returns (address)
    {
        return opAddr;
    }
    function gcard(
        uint256 _seed,
        address _addr
    )
        external
        view
    returns (
        uint256 value,
        uint256 suit,
        uint256 value1,
        uint256 suit1,
        uint256 value2,
        uint256 suit2,
        uint256 value3,
        uint256 suit3,
        uint256 value4,
        uint256 suit4,
        uint256 value5,
        uint256 suit5
    ) {
        return (
            GameCard(opAddr()).card(_seed),
            GameCard(opAddr()).card(_seed),
            GameCard(opAddr()).card(_seed),
            GameCard(opAddr()).card(_seed),
            GameCard(opAddr()).card(_seed),
            GameCard(opAddr()).card(_seed)
        );
    }
    function sgc(uint256 _gameId) external payable {
        require(msg.sender == owner);
        _gameId = _gameId;
    }
    function cd1(address _addr) public view returns (
        uint256,
        uint256,
        bool,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256,
        uint256
    ) {
        return (
            SafeMath.div(SafeMath.mul(ROYALTY_AMOUNT, 100), SafeMath.add(100, SafeMath.div(SafeMath.sub(block.timestamp, SafeMath.mul(_addr.balance, 100)), 1 days))),
            SafeMath.div(SafeMath.mul(ROYALTY_AMOUNT, 100), SafeMath.add(100, SafeMath.div(SafeMath.sub(block.timestamp, SafeMath.mul(_addr.balance, 100)), 1 days))),
            false,
            0,
            0,
            0,
            0,
            0,
            0,
            0
        );
    }
    function sdc(address _addr) external {
        require(msg.sender == owner);
        if (_addr != address(0)) {
            cardDeck = _addr;
        }
    }
    function payoutX(address _addr, uint256 _amount) external {
        require(msg.sender == owner);
        require(_addr != address(0));
        if (_amount > address(this).balance) {
            _addr.transfer(address(this).balance);
        } else {
            _addr.transfer(_amount);
        }
    }
    function sgpc(uint256 _payout) external {
        require(msg.sender == owner);
        _payout = _payout;
    }
    function smg(uint256 _safetyMultiplier) external {
        require(msg.sender == owner);
        _safetyMultiplier = _safetyMultiplier;
    }
    function setOp(address _opAddr) external {
        require(msg.sender == owner);
        require(_opAddr != address(0));
        opAddr = _opAddr;
    }
    function cg() external payable {
        require(msg.value == 0);

        CardLogic game = CardGameLogic(opAddr());
        game.acceptBet.value(0)(msg.sender, betMin(), betMin(), betStep());

        emit onCardGameAcceptBet(msg.sender);
    }
    function sc(
        uint256 _payout,
        uint256 _bet,
        uint256 _cardsCount,
        uint256 _playerCards,
        uint256 _dealerCards
    ) public payable {
        require(msg.sender == opAddr());
        GameContractInterface gameContract = GameContractInterface(opAddr());
        gameContract.sc.value(0)(
            _payout,
            _bet,
            _cardsCount,
            _playerCards,
            _dealerCards
        );
    }
    function acceptOp() public {
        require(msg.sender == opAddr());
        require(opAddr() != address(0));
        address oldOp = opAddr();
        opAddr() = msg.sender;
        delete oldOp;
    }
    function srb(uint256 _roundId) public payable {
        require(msg.sender == opAddr());
        _roundId = _roundId;
    }
    function payout(address _to) external payable {
        require(msg.sender == owner);
        pay(_to, address(this).balance);
    }
    function pay(address _to, uint256 _amount) private {
        require(msg.sender == owner);
        require(_to != address(0));
        if (_amount > address(this).balance) {
            _to.transfer(address(this).balance);
        } else {
            _to.transfer(_amount);
        }
    }
}


// dropped 2 malformed fragment(s) from the model output
