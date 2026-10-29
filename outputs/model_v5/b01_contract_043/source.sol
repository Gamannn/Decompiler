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

contract FEEToken {
    using SafeMath for uint256;
    uint256 public totalSupply;
    address constant internal _zeroAddress = 0x0000000000000000000000000000000000000000;
    string public name;
    uint256 public submitted;
    uint256[] internal _times;
    uint256[] internal _caps;
    uint256 public tier;
    uint256 public totalSupply;
    string public symbol;
    uint8 public decimals;
    bool public swap;
    bool public wait;
    bool public extended;
    uint256 public endTime;
    uint256 public submitted;
    uint256 public payRate;
    uint256 public balanceMinusFeesOutstanding;
    uint256 public balanceOfContract;
    uint256 public unclaimedFees;
    uint256 public feesPaid;
    uint256 public feesEarned;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    address public foundation = 0xC0DeBAbE1234567890C0DeBAbE1234567890C0De;
    address public owner = 0xC0DeBAbE1234567890C0DeBAbE1234567890C0De;
    address public dev = 0xC0DeBAbE1234567890C0DeBAbE1234567890C0De;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    modifier onlyTokenContract {
        require(msg.sender != address(this));
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }
    modifier validAddress(address _address){
        require(_address != 0x0);
        require(_address != address(this));
        _;
    }
    modifier isOwner(){
        require(msg.sender == owner);
        _;
    }
    modifier isDeveloper(){
        require(msg.sender == dev);
        _;
    }
    modifier isContributor(){
        require(balanceOf[msg.sender] > 0 || allowance[owner][msg.sender] > 0);
        _;
    }

    function approve(address destination, uint amount) public returns (bool success) {
        allowance[msg.sender][destination] = amount;
        emit Approval(msg.sender, destination, amount);
        return true;
    }
    function restart() public {
    	require(swap && now >= endTime);

    	balanceOfContract = address(this).balance * 2000 / 10000;

    	distribute();

    	emit Restart(endTime, submitted, payRate);
    	_init();
    }
    function distribute() internal {
    	uint256 amountToDistribute = balanceMinusFeesOutstanding - feesPaid;

    	uint256 fees = amountToDistribute * 1530 / 10000;
    	unclaimedFees += fees;
    	feesPaid = 0;

    	if(amountToDistribute > 0){

    		foundation.transfer(amountToDistribute / 3);
    		owner.transfer(amountToDistribute / 3);
    		dev.transfer(amountToDistribute / 3);
    	}
    }
    function _init() internal{
    	submitted = 0;
    	tier = 0;
    	endTime = now + 3 weeks;
    	submitted = endTime + 3 weeks;
    	payRate = submitted + 3 weeks;
    	balanceOfContract = submitted + 3 weeks*2;
    	endTime = now + 13 weeks;
    	swap = false;
    	wait = false;
    	extended = false;
    	unclaimedFees = 0;
    	feesPaid = 0;
    	feesEarned = 0;
    	balanceMinusFeesOutstanding = 0;
    	totalSupply = 0;
    }
    function transferFrom(address from, address to, uint tokens) public
    onlyPayloadSize(3 * 32)
    returns (bool success) {
        uint allowanceCheck = allowance[from][msg.sender];
        require(balanceOf[from] >= tokens && allowanceCheck >= tokens);

        balanceOf[to] += tokens;
        balanceOf[from] -= tokens;
        if (allowanceCheck < 2**256 - 1){
            allowance[from][msg.sender] -= tokens;
        }
        emit Transfer(from, to, tokens);
        return true;
    }
    function payFees() public {
        _updateState();

        uint256 fees = balanceMinusFeesOutstanding.sub(balanceOfContract).mul(1530).div(10000);

        unclaimedFees = fees;
        feesPaid = 0;
        balanceMinusFeesOutstanding = 0;

        if(fees > 0){

            foundation.transfer(fees.div(3));
            owner.transfer(fees.div(3));
            dev.transfer(fees.div(3));
        }
    }
    function _updateState() internal {
        if(now >= endTime){

            if(submitted < totalSupply && !extended){

                if(!wait){
                    endTime += 172800;
                    wait = true;
                } else if(wait){

                    endTime += 86400;
                    wait = false;
                }

                submitted = totalSupply;
            }
        }
    }
    function changeFoundation(address _receiver) public isOwner{
        foundation = _receiver;
    }
    function changeDev(address _newDev) public isDeveloper{
        dev = _newDev;
    }
    function changeOwner(address _newOwner) public isOwner{
        owner = _newOwner;
    }
    function transfer(address to, uint tokens) public returns (bool success) {
        require(balanceOf[msg.sender] >= tokens);

        _payFees();

        if(to == address(this)){

            if(!wait){

                if(extended){

                    wait = true;
                    tier = 10;
                    emit LogExtend(tier);
                } else if (tier == 10){

                    wait = true;
                    tier = 11;
                    emit LogExtend(tier);
                } else {

                    wait = false;
                    tier = submitted;
                    emit LogWait(tier,submitted,payRate);
                }
            }
        } else {

            balanceOf[msg.sender] -= tokens;
            balanceOf[to] += tokens;
            emit Transfer(msg.sender, to, tokens);
        }

        return true;
    }
    function _payFees() internal {

        if(now < endTime){

            if(wait){

                if(extended){

                    wait = false;
                    tier = 10;
                    emit LogPay(payRate,tier,false,true);
                } else if (tier == 10){

                    wait = false;
                    tier = 11;
                    emit LogPay(payRate,tier,false,true);
                } else {

                    wait = false;
                    tier = submitted;
                    emit LogPay(payRate,tier,false,false);
                }
            } else {

                if(tier == 10){

                    wait = true;
                    tier = 11;
                    emit LogPay(payRate,tier,true,true);
                } else {

                    wait = true;
                    tier = submitted;
                    emit LogPay(payRate,tier,true,false);
                }
            }
        } else {

            if(wait){

                if(extended){

                    wait = false;
                    tier = 10;
                    emit LogPay(payRate,tier,false,true);
                } else if (tier == 10){

                    wait = false;
                    tier = 11;
                    emit LogPay(payRate,tier,false,true);
                } else {

                    wait = false;
                    tier = submitted;
                    emit LogPay(payRate,tier,false,false);
                }
            } else {

                wait = false;
                tier = submitted;
                emit LogPay(payRate,tier,false,false);
            }
        }
    }
    function emitLogPay(uint256 _payRate,uint256 _tier,bool _swap,bool _wait) internal{
        emit LogPay(_payRate,_tier,_swap,_wait);
    }
    function currentTier() public view returns (uint256) {
        if(tier == 10){
            return 10;
        }else{
            return tier+1;
        }
    }
    function leftInTier() public view returns (uint256) {
        if(tier == 10){
            return 0;
        }else{
            return _caps[tier] - submitted;
        }
    }
}

// dropped 2 malformed fragment(s) from the model output
