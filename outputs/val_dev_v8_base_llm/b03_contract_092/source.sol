pragma solidity ^0.4.24;

library GameCard { function _cd(uint256 a0) internal pure returns (uint256) { return a0; } }

library GameToken { function pf(uint256 a0) internal pure returns (uint256) { return a0; } function cd(uint256 a0) internal pure returns (uint256) { return a0; } function sdc(uint256 a0) internal pure returns (uint256) { return a0; } function opAddr(uint256 a0) internal pure returns (uint256) { return a0; } }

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

contract CardGameEthInterface {
	function bc(uint256 _num, address _addr) external;
	function bmc(uint256 _num, uint256 _num1, address _addr) external;
	function cd() external view returns (uint[10]);
	function cd1(address _addr) external view returns (uint[10]);
	function pf(address _addr) external view returns (uint);
	function sdc(address _addr) external view returns (bool);
	function opAddr(address _addr) external view returns (bool);
	function cd(address _addr) external view returns (bool);
	function gcard(uint _num, address _addr) external payable;
	function payout(address _addr) external;
	function payoutX(address _addr, uint _wei) external;
	function sc(uint _num, uint _num1, uint _num2, uint _num3, uint _num4) external;
	function sdc(address _addr) external;
	function setOp(address _addr) external;
	function sgc(uint _num) external;
	function sgpc(uint _num) external;
	function smg(uint _num) external;
	function snpb(uint _num) external;
	function srb(uint _num) external;
}

contract CardGameEth {
    uint[10] private _cd;
    mapping (address => uint[10]) public cd1;
    mapping (address => uint) public pf;
    mapping (address => bool) public sdc;
    mapping (address => bool) public opAddr;
    mapping (address => bool) public cd;
    address owner;
    address newOp;
    event Payout(address indexed user, uint amount);
    modifier onlyOwner { if (msg.sender != owner) revert(); _; }
    modifier onlyOp { if (!opAddr[msg.sender]) revert(); _; }

    function bmc(uint x, uint y, address addr) public onlyOp payable {
        require(x < 10 && y < 10);

        uint amt = msg.value.mul(10**18).div(1000000000000000000);
        uint amt1 = amt.mul(_cd[x]).mul(_cd[y]);
        amt1 = amt1.div(10000).div(10000);

        if (addr.send(amt1)) {
            cd1[addr][x] += 1;
            cd1[addr][y] += 1;
            emit Payout(addr, amt1);
        } else {
            revert();
        }
    }
    function snpb(uint x) public onlyOp payable {
        _cd[x] = msg.value;
    }
    function bc(uint x, address addr) public onlyOp payable {
        require(x < 10);

        uint amt = msg.value.mul(10**18).div(1000000000000000000);
        amt = amt.mul(_cd[x]);

        if (addr.send(amt)) {
            cd1[addr][x] += 1;
            emit Payout(addr, amt);
        } else {
            revert();
        }
    }
    function gcard(uint _i, address _addr) view public returns (uint[10], uint[10], uint[10], uint[10], uint[10], uint[10], uint[10], uint[10], uint[10], uint[10]) {
        return (
            GameCard._cd(_i),
            cd1[_addr][_i],
            GameToken.pf(_addr),
            GameToken.cd(_addr),
            GameToken.sdc(_addr),
            GameToken.opAddr(_addr),
            GameToken.cd(_addr),
            GameToken.sdc(_addr),
            GameToken.opAddr(_addr),
            GameToken.cd(_addr)
        );
    }
    function sgc(uint _i) public onlyOp { _cd[_i] = block.timestamp; }
    function payoutX(address _to, uint _amount) public onlyOp {
        if (_to == address(0)) revert();
        if (_amount > this.balance) {
            _to.transfer(this.balance);
        } else {
            _to.transfer(_amount);
        }
    }
    function sgpc(uint _i) public onlyOp { pf[_cd] = _i; }
    function smg(uint _i) public onlyOp { _cd[0] = _i; }
    function setOp(address _addr) public onlyOwner {
        if (_addr == address(0)) revert();
        newOp = _addr;
    }
    function cg() public {
    	CardGameEthInterface(owner).gcard(0, msg.sender);
    	CardGameEthInterface(owner).payout(msg.sender);

    	emit Payout(msg.sender, 0);
    }
    function sc(
    	uint _num,
    	uint _num1,
    	uint _num2,
    	uint _num3,
    	uint _num4
    ) public onlyOp {
    	CardGameEthInterface(owner).sc(_num, _num1, _num2, _num3, _num4);
    }
    function acceptOp() public {
        require(msg.sender == newOp);
        require(newOp != 0);
        owner = newOp;
        delete newOp;
    }
    function srb(uint x) public onlyOp {
        _cd[x] = msg.value;
    }
    function payout(address addr) public onlyOp {
        transferFromContract(addr, this.balance);
    }
    function transferFromContract(address target, uint amount) private {
        require(target != 0);
        if(amount > this.balance){
            target.transfer(this.balance);
        } else {
            target.transfer(amount);
        }
    }
}

