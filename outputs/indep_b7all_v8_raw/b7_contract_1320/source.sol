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

contract DuelDapp {
    address public owner;
    address public newOwner;
    address public defAgent;
    mapping (address => bool) public Agents;
    uint public fee = 1 finney;
    uint public refGroupFee = 1 finney;
    uint public refLevel1Fee = 1 finney;
    uint public refLevel2Fee = 1 finney;
    uint public min = 1 ether / 10;
    uint public max = 1 ether * 10;
    uint public start = now;
    uint public period = 1 hours;
    Duel[] duels;
    mapping (int => address) public RefGroup;
    mapping (address => address) public RefAddr;
    mapping (address => uint) public rewardGroup;
    mapping (address => uint) public rewardAddr;
    mapping (uint => bool) public AlreadyReward;
    struct Duel {
        int group;
        address player1;
        address player2;
        uint amount;
        uint time;
        bool isClosed;
        bool isResolved;
        bool isWon;
    }
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAgents {
        require(Agents[msg.sender] == true);
        _;
    }

    function setPeriod(uint _period) public onlyOwner {
        period = _period;
        emit PeriodSet(_period);
    }
    function PeriodSet(uint _period) public;
    function setMax(uint _max) public onlyOwner {
        max = _max;
        emit MaxSet(_max);
    }
    function MaxSet(uint _max) public;
    function withdrawRefBoth() public returns(bool){
        require(rewardAddr[msg.sender] > 0 || rewardGroup[msg.sender] > 0);
        uint value = SafeMath.add(rewardAddr[msg.sender], rewardGroup[msg.sender]);
        rewardAddr[msg.sender] = 0;
        rewardGroup[msg.sender] = 0;
        msg.sender.transfer(value);
        emit WithdrawRefBoth(value, msg.sender);
        return true;
    }
    function WithdrawRefBoth(uint value, address addr) public;
    function withdrawRefGroup() public returns(bool){
        require(rewardGroup[msg.sender] > 0);
        uint amount = rewardGroup[msg.sender];
        rewardGroup[msg.sender] = 0;
        msg.sender.transfer(amount);
        emit Withdrawal(amount, msg.sender);
        return true;
    }
    function Withdrawal(uint amount, address sender) public;
    function setRefGroupFee(uint _fee) public onlyOwner {
        refGroupFee = _fee;
        emit SetRefGroupFee(_fee);
    }
    function SetRefGroupFee(uint _fee) public;
    function setRefGroup(int _group, address _addr) public onlyAgents {
        RefGroup[_group] = _addr;
        emit SetRefGroup(_group, _addr);
    }
    function DeleteDuel (uint _i) public {
        Duel storage d = duels[_i];
        require(d.player1 == msg.sender);
        require(d.isClosed == false);
        d.isClosed = true;
        uint amount = SafeMath.mul(d.amount, fee);
        if(now > start){
            uint periods = (now - start) / period + 1;
            rewardGroup[periods] = SafeMath.add(rewardGroup[periods], amount);
        }
        d.player1.transfer(SafeMath.sub(d.amount, amount));
        emit DeleteDuelEvent(_i);
    }
    function withdraw() public onlyOwner returns(bool){
        if(now > start) {
            uint num = (now - start) / period;
            if(AlreadyReward[num] == false) {
                AlreadyReward[num] = true;
                msg.sender.transfer(rewardGroup[addr]);
                emit Withdrawal(rewardGroup[addr], msg.sender);
                return true;
            } else {
                return false;
            }
        }
    }
    function setMin(uint _min) public onlyOwner {
        min = _min;
        emit MinChanged(_min);
    }
    function setFee(uint _fee) public onlyOwner {
        fee = _fee;
        emit FeeChanged(_fee);
    }
    function setRefLevel2Fee(uint _refLevel2Fee) public onlyOwner {
        refLevel2Fee = _refLevel2Fee;
        emit RefLevel2FeeChanged(_refLevel2Fee);
    }
    function acceptOwnership() public {
        if (msg.sender == newOwner) {
            emit OwnershipTransferred(owner, newOwner);
            owner = newOwner;
        }
    }
    function Duels (uint _i) public view returns (address, address, int, uint, uint, bool, bool, bool) {
        return (duels[_i].player1, duels[_i].player2, duels[_i].group, duels[_i].amount, duels[_i].time, duels[_i].isClosed, duels[_i].isResolved, duels[_i].isWon);
    }
    function CreateDuel(address addr) public payable {
        require(msg.value >= min && msg.value <= max);

        Duel memory d = Duel({
            player1 : msg.sender,
            player2 : addr,
            amount : msg.value,
            time : 0,
            isClosed : false,
            isResolved : false,
            isWon : false
        });
        duels.push(d);
        emit CreateDuelEvent(msg.sender, addr, msg.value);
    }
    function CreateDuel(address addr, int group) public payable {
        require(msg.value >= min && msg.value <= max);

        Duel memory d = Duel({
            group : group,
            player1 : msg.sender,
            player2 : addr,
            amount : msg.value,
            time : 0,
            isClosed : false,
            isResolved : false,
            isWon : false
        });
        duels.push(d);
        emit CreateDuelEvent(msg.sender, addr, msg.value);
    }
    function GetWin(uint id) public {
        if(duels[id].isResolved == false){
            if(block.timestamp > duels[id].time + period){
                duels[id].isResolved = true;
                duels[id].isWon = false;
                emit ResolveDuelEvent(id, false);
            } else if(block.timestamp < duels[id].time + period){
                if((msg.sender == duels[id].player1 || msg.sender == duels[id].player2) && msg.sender != duels[id].player1 && msg.sender != duels[id].player2){
                    duels[id].isResolved = true;
                    duels[id].isWon = false;
                    emit ResolveDuelEvent(id, false);
                }
            }
        }

        if(duels[id].isResolved == true && duels[id].isWon == false){

            if(msg.sender == duels[id].player1){
                if(!AlreadyReward[id]){
                    rewardAddr[duels[id].player1] += duels[id].amount - ((duels[id].amount * refLevel1Fee) / 1 ether);
                    AlreadyReward[id] = true;
                    emit RewardEvent(duels[id].player1, duels[id].amount - ((duels[id].amount * refLevel1Fee) / 1 ether));
                }
            } else if(msg.sender == duels[id].player2){
                if(!AlreadyReward[id]){
                    rewardAddr[duels[id].player2] += duels[id].amount - ((duels[id].amount * refLevel1Fee) / 1 ether);
                    AlreadyReward[id] = true;
                    emit RewardEvent(duels[id].player2, duels[id].amount - ((duels[id].amount * refLevel1Fee) / 1 ether));
                }
            }
        }
    }
    function reward(uint id) public view returns(uint) {
        return rewardAddr[id];
    }
    function setRefLevel1Fee(uint _fee) public onlyOwner {
        refLevel1Fee = _fee;
        emit SetRefLevel1Fee(_fee);
    }
    function setRefAddr(address _addr, address _ref) public onlyAgents {
        RefAddr[_addr] = _ref;
        emit SetRefAddr(_addr, _ref);
    }
    function RespondDuel(uint _i) public payable {
        Duel storage d = duels[_i];
        assert(d.isClosed == false);
        assert(msg.value == d.amount);
        assert((msg.sender == d.player1 && d.player2 != address(0)) || msg.sender == d.player2);
        d.isResolved = true;
        d.player2 = msg.sender;
        d.time = block.number;
        emit RespondDuel(_i);
    }
    function withdrawRefAddr() public returns(bool){
        require(rewardAddr[msg.sender] > 0);
        uint amount = rewardAddr[msg.sender];
        rewardAddr[msg.sender] = 0;
        msg.sender.transfer(amount);
        emit WithdrawalFromAddress(amount, msg.sender);
        return true;
    }
    function CreateDuelEvent(address indexed _player1, address indexed _player2, uint _amount, int _group);
    function transferOwnership(address _newOwner) public onlyOwner {
        require(_newOwner != address(0));
        newOwner = _newOwner;
    }
    function setStart(uint _start) public onlyOwner {
        start = _start;
    }
    function updateAgent(address _addr, bool _status) public onlyOwner {
        require(_addr != address(0));
        Agents[_addr] = _status;
        emit UpdateAgent(_addr, _status);
    }
}

