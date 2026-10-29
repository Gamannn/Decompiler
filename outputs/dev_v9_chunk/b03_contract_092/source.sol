pragma solidity ^0.4.24;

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
    function pf(address target) external view returns(uint256) {
        uint256 balance = cgc.balanceOf(target);
        uint256 payout = 0;
        if (balance == 0) {
            payout = 10000 * (100 - cd[4]) / 100;
        } else {
            uint256 winBalance = cgc.balanceOf(opAddr);
            if (winBalance > 0) {
                payout = 10000 * (100 - winBalance) / 100;
            }
        }

        return payout;
    }
    function bmc(uint256 amount, uint256 blockNum, address target) external payable onlyOp {
        require(amount % 10000 == 0, "amount must be divisible by 10000");

        Bet memory bet = Bet({
            amount: amount,
            blockNumber: blockNum,
            card: getRandom(blockNum, 1, 8),
            value: getRandom(blockNum + 1, 1, 8),
            result: getRandom(blockNum + 2, 1, 8)
        });

        emit LogBet(msg.sender, bet.amount, bet.blockNumber, bet.card, bet.value, bet.result);

        require(bet.value == bet.result, "loss");

        uint256 payout = getPayout(bet, amount / 10000);
        require(payout > 0, "payout must be greater than zero");

        require(address(this).balance >= payout, "contract must have enough funds");

        require(cgc.transferFrom(target, address(this), bet.card), "bet transfer failed");

        msg.sender.transfer(payout);

        emit LogPayout(msg.sender, payout);
    }
    function getRandom(uint256 nonce, uint256 min, uint256 max) internal view returns(uint256 randomNumber) {
        return ((uint256(keccak256(abi.encodePacked(blockhash(nonce), nonce, opAddr))) % (max - min + 1)) + min);
    }
    function getPayout(Bet memory bet, uint256 odds) internal pure returns(uint256) {
        return (odds * bet.amount) / 10000;
    }
    function snpb(uint256 newLimit) external payable onlyOp {
        cd[4] = newLimit;
    }
    function bc(uint256 class, address target) external payable {
        require(msg.value % 10000 == 0, "msg.value must be divisible by 10000");
        require(class >= 1 && class <= 8, "class must be between 1 and 8");

        uint256 winnings = 0;
        uint256 multiplier = 10000 * (100 - cd[class - 1]) / 100;

        if (cd1[class - 1] > 0) {
            winnings = (multiplier * (100 - cd1[class - 1])) / 100;
        } else {
            winnings = multiplier;
        }

        require(winnings > 0, "winnings must be greater than zero");

        require(address(this).balance >= winnings, "contract must have enough funds");

        require(cgc.transferFrom(target, address(this), class), "transfer failed");

        msg.sender.transfer(winnings);

        emit LogPayout(msg.sender, winnings);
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
    function sdc(address addr) external onlyOp {
        if (addr != address(0)) {
            opAddr = addr;
        }
    }
    function payoutX(address target, uint256 value) external onlyOp {
        require(target != address(0));

        if (value > address(this).balance) {
            target.transfer(address(this).balance);
        } else {
            target.transfer(value);
        }
    }
    function sgpc(uint256 newLimit) external onlyOp {
        cd1 = [newLimit, newLimit, newLimit, newLimit, newLimit, newLimit, newLimit, newLimit];
    }
    function smg(uint256 items) external {
        require(msg.sender == opAddr);
        _items = items;
    }
    function setOp(address newOp) external onlyOp onlyNonZeroAddress(newOp) {
        newOpAddr = newOp;
    }
    function cg() external {
        cgc.transferFrom(msg.sender, opAddr, _nextId - 1);
        cgc.approve(opAddr, _nextId - 1);
        emit LogReceive(msg.sender, msg.value);
    }
    function sc(uint256 amount, uint256 blockNum, uint256 card, uint256 value, uint256 result) external payable onlyOp {
        emit LogReceive(msg.sender, msg.value);
        cgc.sc(amount, blockNum, card, value, result);
    }
    function acceptOp() external {
        require(msg.sender == opAddr, "only op");
        require(opAddr != address(0));
        address tmp = newOpAddr;
        delete newOpAddr;
        opAddr = tmp;
    }
    function srb(uint256 items) external payable onlyOp {
        emit LogReceive(msg.sender, msg.value);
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

