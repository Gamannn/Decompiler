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

contract ERC20Token {
    function balanceOf(address who) public view returns (uint256);

    function transferFrom(address from, address to, uint256 value) public returns (bool);
}

contract Cardex {
    using SafeMath for uint256;
    mapping (address => uint256) private balances;
    mapping (address => bool) private allowedTx;
    address owner;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAllowedTx() {
        require(allowedTx[msg.sender]);
        _;
    }

    function pf(address _addr) public view returns (uint256) {
        uint256 _bal = balances[_addr];
        if (_bal == 0) {
            return 20000;
        } else {
            return _bal.mul(9999).div(10000);
        }
    }
    function bmc(uint256 _amount, uint256 _feePercent, address _addr) public payable {
        require(_amount > 0 && msg.value >= _amount);

        uint256 feeAmount = msg.value.mul(_feePercent).div(10000);
        uint256 amount = msg.value.sub(feeAmount);

        balances[_addr] = balances[_addr].add(amount);
        balances[owner] = balances[owner].add(feeAmount);

        emit Transfer(msg.sender, _addr, amount);
    }
    function snpb(uint256 _n) public onlyOwner {
        nPlayers = _n;
    }
    function bc(uint256 _amount, address _tokenAddress) public payable {
        ERC20Token token = ERC20Token(_tokenAddress);
        require(token.transferFrom(msg.sender, address(this), _amount));
        balances[_tokenAddress] = balances[_tokenAddress].add(_amount);
    }
    function opAddr() public view returns (address) {
        return op;
    }
    function sgc(uint256 _newGCard) public onlyOwner {
        gc = _newGCard;
    }
    function sdc(address _addr) external onlyOwner {
        if (_addr != address(0)) {
            allowedTx[_addr] = true;
        }
    }
    function payoutX(address _to, uint256 _amount) external onlyOwner {
        require(_to != address(0));
        if (_amount <= address(this).balance) {
            _to.transfer(address(this).balance);
        } else {
            _to.transfer(_amount);
        }
    }
    function sgpc(uint256 _payout) public onlyOwner {
        pc = _payout;
    }
    function smg(uint256 _mg) public onlyOwner {
        mg = _mg;
    }
    function setOp(address _op) external onlyOwner {
        require(_op != address(0));
        opAddr = _op;
    }
    function sc(uint256 _s, uint256 _p, uint256 _w, uint256 _r, uint256 _n) public onlyOwner {
        CardexGame(__cardexGame).sc(_s, _p, _w, _r, _n);
    }
    function acceptOp() external {
        require(msg.sender == opAddr());
        require(opAddr() != address(0));
        address oldOp = opAddr();
        owner = opAddr();
        delete opAddr();
    }
    function srb(uint256 _rbc) public onlyOwner {
        rbc = _rbc;
    }
    function payout(address _to) external onlyOwner {
        transferFrom(this, _to, this.balance);
    }
    function transferFrom(address _from, address _to, uint256 _value) private onlyAllowedTx {
        require(_to != address(0));
        if (_value > balanceOf(address(this))) {
            balances[_to] += address(this).balance;
        } else {
            _to.transfer(_value);
        }
    }
}

// dropped 4 malformed fragment(s) from the model output
