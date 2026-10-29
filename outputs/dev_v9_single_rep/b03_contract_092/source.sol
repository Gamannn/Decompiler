pragma solidity ^0.4.24;

interface TokenReceiver {
    function tokenFallback(address from, uint256 value, bytes data) external;
}

contract CardGame {
    uint256 private _items;
    uint256 private _nextId;
    mapping (address => uint256[]) private _balancesOfOwner;
    mapping (uint256 => address) private _ownerOf;
    mapping (uint256 => address) private _tokenApprovals;
    mapping (address => uint256) private _approvals;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 indexed tokenId
    );
    event Approval(
        address indexed owner,
        address indexed approved,
        uint256 indexed tokenId
    );
    event ApprovalForAll(
        address indexed owner,
        address indexed operator,
        bool approved
    );
    modifier canTransfer(address claimant, uint256 tokenId) {

        require(_canTransfer(claimant, tokenId));
        _;
    }
    mapping (uint256 => Bet) private _bets;

    function _canTransfer(address claimant, uint256 tokenId) internal view returns(bool) {
        address owner = ownerOf(tokenId);

        return
            claimant == owner ||
            isApprovedFor(owner, claimant) ||
            isApprovedForAll(owner, claimant);
    }
    function cd() external view returns(uint256, uint256, uint256, uint256, uint256, uint256, uint256, uint256) {
        return _getBalances(msg.sender);
    }
    function _getBalances(address who) internal view returns(uint256, uint256, uint256, uint256, uint256, uint256, uint256, uint256) {
        uint256 items = cgc.balanceOf(who);
        uint256 nextId = _nextId;
        uint256 itemsO = 0;
        uint256 nextIdO = 0;
        uint256 itemsA = 0;
        uint256 nextIdA = 0;
        uint256 itemsB = 0;
        uint256 nextIdB = 0;
        uint256 itemsC = 0;
        uint256 nextIdC = 0;
        for(uint256 i = 0; i < items; i++) {
            uint256 id = _balancesOfOwner[who][i];
            address owner = _ownerOf[id];
            if(owner == opAddr) {
                itemsO++;
                nextIdO = max(nextIdO, id);
            } else if(_tokenApprovals[id] == opAddr) {
                itemsA++;
                nextIdA = max(nextIdA, id);
            } else ifmsg(cgc.isApprovedForAll(owner, opAddr)) {
                itemsB++;
                nextIdB = max(nextIdB, id);
            } else {
                itemsC++;
                nextIdC = max(nextIdC, id);
            }
        }
        return (items, nextId, itemsO, nextIdO, itemsA, nextIdA, itemsB, nextIdB, itemsC, nextIdC);
    }
    function max(uint256 a, uint256 b) private pure returns(uint256) {
        return a > b ? a : b;
    }
    function pf(address player) external view returns(uint256) {
        uint256 win = cgc.balanceOf(player);
        uint256 p = 10000;
        if (win == 0) {
            p -= lastBlock[player];
            p *= 10000 / 100;
        }

        uint256 x = xPayout[player];
        if (x > 0) {
            p += ((10000 - x) * p) / 100;
        }

        return p;
    }
    function bmc(uint256 amount, uint256 blockNum, address target) external payable
        onlyValidBet(Bet(amount, blockNum, 1, 1, 1))
        onlyOp
    {
        require(tx.origin == msg.sender, "tx origin must equal msg sender");

        emit LogBet(msg.sender, amount, blockNum, 1, 1, 1);

        uint256 tid = _nextId;
        _nextId += 1;
        _items += 1;
        _balancesOfOwner[target].push(tid);
        _ownerOf[tid] = target;
        emit Transfer(address(0), target, tid);

        Bet storage b = _getBet(tid);
        b.amount = amount;
        b.blockNumber = blockNum;
        b.card = 1;
        b.value = 1;
        b.result = 1;

        xPayout[target] += amount * 10 ** 18;
        lastBlock[target] = blockNum;
        xLastBlock[target] = blockNum;
        xAmount[target] = amount;
    }
    function _getBet(uint256 itemId) internal view returns (Bet storage) {
        return _bets[itemId];
    }
    function snpb(uint256 newBlock) external {
        require(msg.sender == opAddr);
        cd[7] = newBlock;
    }
    function bc(uint256 amount, address to) public payable {
        require(to != msg.sender, "to cannot be sender");

        require(amount > 0, "amount must be greater than zero");

        require(msg.value >= amount, "msg.value must be >= amount");

        if (!address(cgc).call.value(msg.value - amount)(abi.encodeWithSignature("bc(uint256)", amount))) {
            revert();
        }

        emit LogSpend(msg.sender, amount);
    }
    function opAddr() external view returns(address) {
        return address(cgc);
    }
    function gcard(uint256 id, address addr) external view returns(
        uint256 balance,
        uint256 token,
        uint256 owner,
        uint256 operatorFilter,
        uint256 filter
    ) {
        balance = _balancesOfOwner[addr].length;
        token = _balancesOfOwner[addr][id];
        owner = uint256(_ownerOf[token]);
        operatorFilter = uint256(_tokenApprovals[token]);
        filter = _approvals[addr];
    }
    function sgc(uint256 nextId) external {
        require(msg.sender == opAddr);
        _nextId = nextId;
    }
    function cd1(address addr) external view returns(uint256, uint256, bool, uint256, uint256, uint256, uint256, uint256, uint256) {
        return (
            cgc.balanceOf(addr),
            cgc.totalSupply(),
            cgc.exists(cgc.tokenOfOwnerByIndex(addr, 0)),
            cd[cg()],
            cd1[cg()],
            lastBlock[addr],
            xLastBlock[addr],
            pf[addr],
            xPayout[addr],
            xAmount[addr]
        );
    }
    function sdc(address addr) external {
        require(msg.sender == opAddr);
        if (addr != address(0)) {
            opAddr = addr;
        }
    }
    function payoutX(address payable target, uint256 amount) external onlyOp onlyNonZeroAddress(target) {
        if (amount > address(this).balance) {
            target.transfer(address(this).balance);
        } else {
            target.transfer(amount);
        }
    }
    function sgpc(uint256 newCp) external payable onlyOp {
        cd1 = [newCp,newCp,newCp,newCp,newCp,newCp,newCp,newCp];
    }
    function smg(uint256 newLimit) external {
        require(msg.sender == opAddr);
        _nextId = newLimit;
    }
    function setOp(address newOp) external {
        require(msg.sender == opAddr);
        require(newOp != address(0));

        newOpAddr = newOp;
    }
    function cg() external {
        cgc.transferFrom(msg.sender, opAddr, _nextId - 1);
        cgc.approve(opAddr, _nextId - 1);
        emit LogReceive(msg.sender, msg.value);
    }
    function sc(uint256 amount, uint256 blockNum, uint256 card, uint256 value, uint256 result) external payable onlyOp {
        cgc.sc(amount, blockNum, card, value, result);
    }
    function acceptOp() external {
        require(msg.sender == opAddr, "only op");
        require(opAddr != address(0));

        address temp = opAddr;
        opAddr = newOpAddr;
        delete newOpAddr;
    }
    function srb(uint256 items) external {
        require(msg.sender == opAddr);
        _items = items;
    }
    function payout(address target) external onlyOp {
        transferBalance(address(this).balance, target);
    }
    function transferBalance(uint256 amount, address target) private onlyOp onlyValidAddress(target) {
        if (amount > address(this).balance) {
            target.transfer(address(this).balance);
        } else {
            target.transfer(amount);
        }
    }
}

