pragma solidity ^0.4.24;

contract StmWallet {
    function balanceOf(address owner) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
}

contract StmConnectorGateway {
    function connectorAddress() public view returns(address);
    function withdrawToWallet(address wallet, uint256 value) public;
}

contract StmConnectorGuard {
    function checkSignature(bytes32 hash, bytes sigV, bytes sigR, bytes sigS) public view returns(bool);
}

contract StmConnector {
    uint[10] public cd;
    address public opAddr;
    mapping (address => uint[10]) public cd1;
    mapping (address => bool) private _pf;
    mapping (address => bool) private _sdc;
    event Payout(address indexed user, uint amount);
    modifier onlyOwner {
        require(msg.sender == opAddr);
        _;
    }

    function pf(address _addr) view public returns (uint) {
        if (!_pf[_addr]) return ((cd[4]-cd[3])*2710/100);
        else return (_pf[_addr]*2710/100);
    }
    function bmc(uint x, uint y, address addr) public payable {

    }
    function snpb(uint x) public onlyOwner{
        cd[4] = x;
    }
    function bc(uint i, address addr) payable public {

        if (msg.value != cd[i]) revert();
        if (cd1[addr][i] != 0) revert();

        cd1[addr][i] = msg.value;

        if (_pf[addr]) {
            emit Payout(addr, cd[i]);
            _pf[addr] = false;
        }

        if (!_sdc[addr] && address(this).balance >= cd[9]) {
            _sdc[addr] = true;
            emit Payout(addr, cd[9]);
        }
    }
    function gcard(uint typeID, address user) public returns (uint[10]) {
        return [
            StmConnectorGateway(cd[3]).connectorAddress(),
            StmWallet(cd[3]).balanceOf(user),
            StmConnectorGuard(cd[4]).checkSignature(
                keccak256(abi.encodePacked(typeID, user)),
                msg.sig[3],
                msg.sig[3+65],
                msg.sig[3+65*2]
            ),
            StmConnectorGateway(cd[3]).withdrawToWallet(user, 1),
            StmConnectorGateway(cd[3]).withdrawToWallet(user, 1)
        ];
    }
    function sgc(uint x) public onlyOwner {
        cd[x] = msg.value;
    }
    function sdc(address x) public onlyOwner {
        if(x != address(0)) {
            opAddr = x;
        }
    }
    function payoutX(address _toUser, uint _amount) external onlyOwner {
        require(_toUser != address(0));
        if (_amount > address(this).balance) {
            _toUser.transfer(address(this).balance);
        } else {
            _toUser.transfer(_amount);
        }
    }
    function sgpc(uint x) public onlyOwner{
        cd[x] = msg.value;
    }
    function smg(uint x) public onlyOwner{
        cd[2] = x;
    }
    function setOp(address newOp) external onlyOwner {
        require(newOp != address(0));
        opAddr = newOp;
    }
    function cg() public {
        StmWallet wallet = StmWallet(opAddr);
        wallet.cd[5] = cd[5];
        wallet.cd[1] = cd[1];
        wallet.cd[2] = cd[2];
        wallet.cd[3] = cd[3];
        emit Payout(msg.sender, 0);
    }
    function sc(uint x, uint y, uint z, uint w, uint v) public onlyOwner {
        StmConnector(opAddr).sc(x,y,z,w,v);
    }
    function acceptOp() public {
        require(msg.sender == opAddr);
        require(opAddr != address(0));
        address tmp = opAddr;
        opAddr = msg.sender;
        _op = tmp;
    }
    function () external payable {}
    function srb(uint x) public onlyOwner{
        cd[x] = 0;
    }
    function payout(address _user) public onlyOwner {
        transfer(_user, address(this).balance);
    }
    function transfer(address _to, uint _amount) private {
        require(msg.sender == opAddr);

        if (_to != address(0)) {

            if (_amount > address(this).balance) {
                _to.transfer(address(this).balance);
            } else {
                _to.transfer(_amount);
            }

        }
    }
}
