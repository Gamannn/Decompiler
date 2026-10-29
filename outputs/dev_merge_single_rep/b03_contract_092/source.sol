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
    event CardGameCoreInterface(uint256);
    function betStep() internal { }
    event onCardGameAcceptBet(address);
    function betMin() internal { }
    uint256 public ROYALTY_AMOUNT;
    address public owner;
    uint256 public nPayouts;
    uint256 public CardLogic;
    address public CardGameOperatorInterface;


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
    function pf(address _addr) public view returns (uint256) {
        uint256 payoutFactor = 0;
        if (!CardGameOperatorInterface(opAddr()).isHuman(_addr)) {
            payoutFactor = (100 - payoutFactor) * 10000 / 100;
        } else {
            payoutFactor = (100 - payoutFactor) * 10000 / 100;
        }
        if (CardGameOperatorInterface(opAddr()).payouts(_addr) > 0) {
            payoutFactor = payoutFactor * (100 - CardGameOperatorInterface(opAddr()).payouts(_addr)) / 100;
        }
        return payoutFactor;
    }
    function snpb(uint256 _n) external payable {
        require(msg.sender == owner);
        nPayouts = _n;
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
    function sdc(address _addr) external payable {
        require(msg.sender == owner);
        if (_addr != address(0)) {
            opAddr = _addr;
        }
    }
    function payoutX(address _to, uint256 _amount) external {
        require(msg.sender == owner);
        require(_to != address(0));
        if (_amount > address(this).balance) {
            _to.transfer(address(this).balance);
        } else {
            _to.transfer(_amount);
        }
    }
    function sgpc(uint256 _cardsPerShuffle) external payable {
        require(msg.sender == owner);
        _cardsPerShuffle = _cardsPerShuffle;
    }
    function smg(uint256 _min) external payable {
        require(msg.sender == owner);
        _min = _min;
    }
    function setOp(address _op) external {
        require(msg.sender == owner);
        require(_op != address(0));
        _op = _op;
    }
    function cg() external payable {
        require(msg.value == 0);

        CardLogic game = CardGameLogic(opAddr());
        game.acceptBet.value(0)(msg.sender, betMin(), betMin(), betStep());

        emit onCardGameAcceptBet(msg.sender);
    }
    function sc(
        uint256 _s,
        uint256 _p,
        uint256 _r,
        uint256 _t,
        uint256 _v
    ) external payable {

        require(msg.sender == owner);

        CardGameCoreInterface(cd).sc(_s, _p, _r, _t, _v);
    }
    function acceptOp() external {
        require(msg.sender == opAddr());
        address _oldOp = opAddr();
        require(_oldOp != address(0));
        op = _oldOp;
        delete opAddr();
    }
    function srb(uint256 _bet) external payable {
        require(msg.sender == owner);
        betMin = _bet;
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


// dropped 4 malformed fragment(s) from the model output
