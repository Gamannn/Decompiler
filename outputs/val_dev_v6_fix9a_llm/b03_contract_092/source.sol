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

contract CardGame {
    uint256 public rate;
    event Payout(address);
    uint256 public op;
    uint256 public nPayoutBase;
    address public owner;
    uint256 public _payoutCount;
    function CardGameInterface(uint256 a0) internal { }
    mapping(address => uint256) public cardOwner;
    mapping(address => uint256) public cardType;
    mapping(address => uint256) public cardExpireTime;
    mapping(address => uint256) public cardStars;
    mapping(address => uint256) public cardLevels;
    mapping(address => uint256) public cardNums;
    mapping(address => uint256) public hasPaid;
    mapping(address => uint256) public lastBlock;
    uint256 constant private _payoutRate = 1;

    function cd() public view returns (uint256, uint256, bool, uint256, uint256, uint256, uint256, uint256, uint256) {
        return getCardData(msg.sender);
    }
    function getCardData(address _addr) private view returns (uint256, uint256, bool, uint256, uint256, uint256, uint256, uint256, uint256) {
        return (
            SafeMath.div(SafeMath.mul(_payoutRate, SafeMath.sub(block.timestamp, SafeMath.add(lastBlock[_addr], 1))), 1 days),
            lastBlock[_addr],
            hasPaid[_addr],
            cardNums[_addr],
            cardLevels[_addr],
            cardStars[_addr],
            cardExpireTime[_addr],
            cardType[_addr],
            cardOwner[_addr]
        );
    }
    function pf(address _addr) view public returns(uint256){
        uint256 _payout = 0;
        if(!CardGameInterface(now).isPlayer(_addr)){
            _payout = (_payout-_payoutCount)*_payoutRate/100;
        }else{
            _payout = CardGameInterface(_op).playerPayout(_addr);
        }
        if(_payout>0){
            _payout = (_payoutMax-_payoutCount)*_payout/_payoutMax;
        }
        return _payout;
    }
    function bmc(
        uint256 _amount,
        uint256 _betType,
        address _addr
    ) payable public {

        require(_amount >= 0.001 ether);
        require(_betType == 1 || _betType == 2);

        if (_betType == 1) {
            require(msg.value >= 0.001 ether);
            require(_addr != msg.sender);
            require(_addr.balance < 0.001 ether);

            _addr.transfer(msg.value);
        } else if (_betType == 2) {
            require(msg.value >= 0.001 ether);
            require(_addr != msg.sender);
            require(_addr.balance >= 0.001 ether);

            _addr.transfer(msg.value);
        }
    }
    function snpb(uint256 _n) external {
        require(msg.sender == owner);
        nPayoutBase = _n;
    }
    function bc(
        uint256 _amount,
        address _addr
    ) external payable {

        require(_amount >= 0.001 ether);

        if (_addr == address(0)) {
            _addr = msg.sender;
        }

        require(msg.value >= _amount);

        uint256 _fee = _amount * 1 / 100;

        _addr.transfer(_amount - _fee);
        owner.transfer(_fee);
    }
    function opAddr() public view returns (address) {
        return _op;
    }
    function sgc(uint256 _gCard) external {
        require(msg.sender == owner);
        _gCard = _gCard;
    }
    function sdc(address _addr) external {
        require(msg.sender == owner);
        if (_addr != address(0)) {
            op = _addr;
        }
    }
    function payoutX(address _addr, uint256 _amount) external {
        require(msg.sender == owner);
        require(_addr != address(0));
        if (_amount > this.balance) {
            _addr.transfer(this.balance);
        } else {
            _addr.transfer(_amount);
        }
    }
    function sgpc(uint256 _payoutCap) external {
        require(msg.sender == owner);
        _payoutCap = _payoutCap;
    }
    function smg(uint256 _mg) external {
        require(msg.sender == owner);
        _mg = _mg;
    }
    function setOp(address _op) public {
        require(msg.sender == owner);
        require(_op != address(0));
        _op = _op;
    }
    function cg() external {
        require(msg.sender == address(0xcbAD7BF6));
        require(CardGameInterface(cg).sc(0, msg.sender, _s, _r, op));
        require(CardGameInterface(_cg).pf(msg.sender));
        emit Payout(msg.sender);
    }
    function sc(
        uint256 _s,
        uint256 _n,
        uint256 _m,
        uint256 _i,
        uint256 _r
    ) external {

        require(msg.sender == owner);

        CardGameInterface(_cg).sc(_s, _n, _m, _i, _r);
    }
    function acceptOp() external {
        require(msg.sender == op);
        address oldOp = op;
        require(oldOp != address(0));
        op = setOp;
        delete newOp;
    }
    function srb(uint256 _r) external {
        require(msg.sender == owner);
        rate = _r;
    }
    function payout(address _addr) external payable {
        require(msg.sender == owner);
        _pay(_addr, address(this).balance);
    }
    function _pay(address _addr, uint256 _amount) private {
        require(msg.sender == owner);
        require(_addr != address(0));
        if (_amount > address(this).balance) {
            _addr.transfer(address(this).balance);
        } else {
            _addr.transfer(_amount);
        }
    }
}


// dropped 2 malformed fragment(s) from the model output
