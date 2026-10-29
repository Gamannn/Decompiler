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

contract Duel {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    address public defAgent;
    mapping(address => bool) public Agents;
    uint256 public fee;
    uint256 public refGroupFee;
    uint256 public refLevel1Fee;
    uint256 public refLevel2Fee;
    uint256 public max;
    uint256 public min;
    uint256 public start;
    uint256 public period;
    DuelItem[] private Duels;
    mapping(int256 => address) public RefGroup;
    mapping(address => address) public RefAddr;
    mapping(address => uint256) public rewardGroup;
    mapping(address => uint256) public rewardAddr;
    mapping(uint256 => bool) public AlreadyReward;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed nextOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyAgents(){
    	require(Agents[msg.sender] == true);
    	_;
    }
    struct DuelItem{
    	address addr;
    	int256 group;
    	uint256 time;
    	bool isRespond;
    	bool isWin;
    }
    event CreateDuelEvent(address addr,int256 group,uint256 time);
    event RespondDuelEvent(uint256 index);
    event GetWinEvent(uint256 index);
    event WithdrawEvent(address addr,uint256 amount);
    event WithdrawRefGroupEvent(address addr,uint256 amount);
    event WithdrawRefAddrEvent(address addr,uint256 amount);
    event WithdrawRefBothEvent(address addr,uint256 amount);
    event UpdateAgentEvent(address agent,bool status);
    event SetFeeEvent(uint256 fee);
    event SetRefGroupFeeEvent(uint256 fee);
    event SetRefLevel1FeeEvent(uint256 fee);
    event SetRefLevel2FeeEvent(uint256 fee);
    event SetMaxEvent(uint256 max);
    event SetMinEvent(uint256 min);
    event SetPeriodEvent(uint256 period);
    event SetStartEvent(uint256 start);
    event SetDefAgentEvent(address agent);
    event SetRefAddrEvent(address addr,address ref);
    event SetRefGroupEvent(int256 group,address ref);
    event TransferOwnershipEvent(address newOwner);
    event AcceptOwnershipEvent();

    function setPeriod(uint256 _period) external onlyOwner{
    	period = _period;
    	emit SetPeriodEvent(_period);
    }
    function setMax(uint256 _max) external onlyOwner{
    	max = _max;
    	emit SetMaxEvent(_max);
    }
    function withdrawRefBoth() public returns(bool){
    	require(rewardGroup[msg.sender]>0 || rewardAddr[msg.sender]>0);
    	uint256 amount = rewardGroup[msg.sender].add(rewardAddr[msg.sender]);
    	rewardGroup[msg.sender]=0;
    	rewardAddr[msg.sender]=0;
    	msg.sender.transfer(amount);
    	emit WithdrawRefBothEvent(msg.sender,amount);
    	return true;
    }
    function withdrawRefGroup() public returns(bool){
    	require(rewardGroup[msg.sender] > 0);
    	uint256 amount = rewardGroup[msg.sender];
    	rewardGroup[msg.sender] = 0;
    	msg.sender.transfer(amount);
    	emit WithdrawRefGroupEvent(msg.sender,amount);
    	return true;
    }
    function setRefGroupFee(uint256 _fee) external onlyOwner{
    	refGroupFee = _fee;
    	emit SetRefGroupFeeEvent(_fee);
    }
    function setRefGroup(int256 group,address ref) external onlyAgents{
    	RefGroup[group] = ref;
    	emit SetRefGroupEvent(group,ref);
    }
    function DeleteDuel(uint256 index) external{
    	DuelItem storage duelist = Duels[index];
    	require(duelist.addr == msg.sender);
    	require(duelist.isRespond == false);
    	duelist.isRespond = true;
    	uint256 reward = duelist.addr.balance.mul(fee).div(10000);
    	if(now > start){
    		reward = reward.mul((now-start)/period+1);
    	}
    	rewardGroup[1] = rewardGroup[1].add(reward);
    	duelist.addr.transfer(reward.sub(rewardGroup[1]));
    	emit DeleteDuelEvent(index);
    }
    function withdraw() public onlyOwner returns(bool){
    	if(now > start){
    		uint256 len = Duels.length.sub(1).div(period);
    		for(uint i=1;i<=len;i++){
    			if(!AlreadyReward[i]){
    				AlreadyReward[i] = true;
    				msg.sender.transfer(rewardGroup[Duels[i].addr]);
    				emit GetWinEvent(i);
    				return true;
    			}
    		}
    	}
    	return false;
    }
    function setMin(uint256 _min) external onlyOwner{
    	min = _min;
    	emit SetMinEvent(_min);
    }
    function setFee(uint256 _fee) external onlyOwner{
    	fee = _fee;
    	emit SetFeeEvent(_fee);
    }
    function setRefLevel2Fee(uint256 _fee) external onlyOwner{
    	refLevel2Fee = _fee;
    	emit SetRefLevel2FeeEvent(_fee);
    }
    function acceptOwnership() public {
      require(msg.sender == newOwner);
      emit TransferOwnershipEvent(newOwner);
      owner = newOwner;
    }
    function Duels(uint256 index) public view returns(address addr,int256 group,uint256 time,bool isRespond,bool isWin){
    	return(Duels[index].addr,Duels[index].group,Duels[index].time,Duels[index].isRespond,Duels[index].isWin);
    }
    function CreateDuel(address addr) payable public{

    	require(msg.value >= min && msg.value <= max);

    	Duels.push(DuelItem({
    		addr : msg.sender,
    		group : int256(addr),
    		time : now,
    		isRespond : false,
    		isWin : false
    	}));

    	emit CreateDuelEvent(msg.sender,int256(addr),now);
    }
    function GetWin(uint256 index) external {
    	require(Duels[index].isRespond == true && Duels[index].isWin == true);
    	require(block.timestamp > Duels[index].time.add(period));
    	require(AlreadyReward[index] == false);

    	uint256 amount = rewardGroup[RefGroup[Duels[index].group]] + rewardAddr[RefAddr[Duels[index].addr]];
    	rewardGroup[RefGroup[Duels[index].group]] = 0;
    	rewardAddr[RefAddr[Duels[index].addr]] = 0;
    	AlreadyReward[index] = true;

    	msg.sender.transfer(amount);
    	emit GetWinEvent(index);
    }
    function reward(uint256 index) public view returns(uint256){
    	return rewardGroup[Duels[index].addr];
    }
    function setRefLevel1Fee(uint256 _fee) external onlyOwner{
    	refLevel1Fee = _fee;
    	emit SetRefLevel1FeeEvent(_fee);
    }
    function setRefAddr(address addr,address ref) external onlyAgents{
    	RefAddr[addr] = ref;
    	emit SetRefAddrEvent(addr,ref);
    }
    function RespondDuel(uint256 index) external payable{

    	require(Duels[index].isRespond != true);

    	require(msg.value == Duels[index].time);

    	require((msg.sender == Duels[index].addr) || (Duels[index].addr == address(0)));

    	Duels[index].isRespond = true;
    	Duels[index].addr = msg.sender;
    	Duels[index].time = block.number;

    	emit RespondDuelEvent(index);
    }
    function withdrawRefAddr() public returns(bool){
    	require(rewardAddr[msg.sender] > 0);
    	uint256 amount = rewardAddr[msg.sender];
    	rewardAddr[msg.sender] = 0;
    	msg.sender.transfer(amount);
    	emit WithdrawRefAddrEvent(msg.sender,amount);
    	return true;
    }
    function CreateDuel(address addr,int256 group) payable public{

    	require(msg.value >= min && msg.value <= max);

    	require(RefAddr[addr] != address(0));

    	Duels.push(DuelItem({
    		addr : msg.sender,
    		group : group,
    		time : now,
    		isRespond : false,
    		isWin : false
    	}));

    	emit CreateDuelEvent(addr,group,msg.value);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      newOwner = _newOwner;
    }
    function setStart(uint256 _start) external onlyOwner{
    	start = _start;
    }
    function updateAgent(address agent,bool status) external onlyOwner{
    	require(agent != address(0));
    	Agents[agent] = status;
    	emit UpdateAgentEvent(agent,status);
    }
}

