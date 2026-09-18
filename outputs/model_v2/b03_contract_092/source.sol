pragma solidity ^0.4.24;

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

contract CardGame {
    using SafeMath for uint256;
    mapping (address => uint256) public pf;
    mapping (address => uint256) public cd1;
    mapping (address => uint256) public cd;
    mapping (address => uint256) public sdc;
    mapping (address => uint256) public sc;
    mapping (address => uint256) public sgpc;
    mapping (address => uint256) public smg;
    mapping (address => uint256) public snpb;
    address owner;
    address op;
    address bmc;
    event Payout(address indexed _to, uint256 _amount);
    event PayoutX(address indexed _to, uint256 _amount);
    event SetOwner(address indexed _owner);
    event SetOp(address indexed _op);
    event SetBMC(address indexed _bmc);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyOp() {
        require(msg.sender == op);
        _;
    }
    modifier onlyBMC() {
        require(msg.sender == bmc);
        _;
    }

    function pf(address _addr) public view returns (uint256) {
        uint256 _pf = pf[_addr];
        if (_pf > 0) {
            return _pf.mul(100).div(100);
        } else {
            return 100;
        }
    }
    function bmc(uint256 _id, uint256 _bet, address _addr) external payable onlyBMC {
        require(_bet > 0 && _bet <= 1 ether);

        uint256 _win = 0;
        uint256 _payout = 0;
        uint256 _sdc = 0;
        uint256 _sc = 0;
        uint256 _sgpc = 0;
        uint256 _smg = 0;
        uint256 _snpb = 0;

        (_win, _payout, _sdc, _sc, _sgpc, _smg, _snpb) = sc[_addr].div(100).mul(100 - _bet.mul(100).div(1 ether));

        sc[_addr] = _sdc;
        cd1[_addr] = _sc;
        sgpc[_addr] = _sgpc;
        smg[_addr] = _smg;
        snpb[_addr] = _snpb;

        cd[_addr] += _payout;

        emit Payout(_addr, _payout);
    }
    function snpb(uint256 _snpb) external onlyBMC {
        snpb = _snpb;
    }
    function opAddr() public view returns (address) {
        return op;
    }
    function sgc(uint256 _sgc) external onlyBMC {
        sgpc[msg.sender] = _sgc;
    }
    function sdc(address _addr) external onlyBMC {
        if (_addr != address(0)) {
            owner = _addr;
        }
    }
    function payoutX(address _to, uint256 _amount) external onlyBMC {
        require(_to != address(0));
        if (_amount > address(this).balance) {
            _to.transfer(address(this).balance);
        } else {
            _to.transfer(_amount);
        }
    }
    function sgpc(uint256 _sgpc) external onlyBMC {
        sgpc[msg.sender] = _sgpc;
    }
    function smg(uint256 _smg) external onlyBMC {
        smg = _smg;
    }
    function setOp(address _op) external onlyBMC {
        require(_op != address(0));
        op = _op;
    }
    function cg() external {
        CardGame(owner).sc(1, 1, 1, 1, 1);
        CardGame(op).sc(1, 1, 1, 1, 1);
        emit PayoutX(msg.sender, 1000000000000000000);
    }
    function sc(uint256 _s, uint256 _p, uint256 _n, uint256 _m, uint256 _t) external onlyBMC {
        CardGame(_bmc).sc(_s, _p, _n, _m, _t);
    }
    function acceptOp() external onlyBMC {
        require(op != address(0));
        address tmp = op;
        op = bmc;
        bmc = tmp;
    }
    function srb(uint256 _value) external onlyBMC {
        owner = _value;
    }
    function payout(address _to) external onlyBMC {
        _payout(_to, address(this).balance);
    }
    function _payout(address _to, uint256 _amount) internal onlyBMC {
        require(_to != address(0));
        if (_amount > address(this).balance) {
            _to.transfer(address(this).balance);
        } else {
            _to.transfer(_amount);
        }
    }
}

// dropped 4 malformed fragment(s) from the model output
