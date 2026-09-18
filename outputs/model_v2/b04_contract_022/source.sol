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

contract ShrimpsFarm {
    using SafeMath for uint256;
    ShrimpsToken public tokenContract;
    uint256 public EGGS_TO_HATCH_1SHRIMP=86400;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public ceoAddress;
    mapping (address => uint256) public hatcheryShrimp;
    mapping (address => uint256) public claimedEggs;
    mapping (address => uint256) public lastHatch;
    mapping (address => address) public referrals;
    uint256 public marketEggs;
    uint256 public getBalance;
    uint256 public getContractDividends;
    event onHatchShrimpsEvent(address player, uint256 eggsUsed, uint256 shrimpBought);
    event onSellEggsEvent(address player, uint256 eggsSold, uint256 eggValue);
    event onReinvestEggsEvent(address player, uint256 eggsReinvested);
    modifier onlyBagholders {
        require(myShrimp() > 0);
        _;
    }
    modifier onlyStronghands {
        require(yourPower() > 10000);
        _;
    }
    modifier onlyCEO {
        require(msg.sender==ceoAddress);
        _;
    }
    modifier antiEarlyWhale(uint256 quantity){
        address _customerAddress = msg.sender;
        require(customerHoldTokens(_customerAddress) >= quantity );
        _;
    }
    function customerHoldTokens(address _customerAddress) private view returns(uint256){
        return tokenContract.balanceOf(_customerAddress);
    }
    function initializeShrimpsFarm(address _tokenAddr, address _ceoAddress) public{
        require(!initialized);
        initialized=true;
        tokenContract = ShrimpsToken(_tokenAddr);
        ceoAddress=_ceoAddress;
    }
}

contract ShrimpsToken {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    string public name;
    string public symbol;
    uint8 public decimals;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    constructor(string _name, string _symbol, uint8 _decimals, uint256 _supply) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
        totalSupply = _supply * 10 ** uint256(decimals);
        balances[msg.sender] = totalSupply;
        emit Transfer(0x0, msg.sender, totalSupply);
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function ceoAddress() public view returns(address){
        return ceoAddress;
    }
    function getBalance() public view returns(uint256){
        return tokenContract.balanceOf(this);
    }
    function initialized() public view returns(bool){
        return initialized;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function calculateEggBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateTrade(eth,contractBalance,marketEggs);
    }
    function marketEggs() public view returns(uint256){
        return marketEggs;
    }
    function seedMarket(uint256 eggs) public onlyCEO{
        initialized = true;
        marketEggs = eggs;
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,4),100);
    }
    function getMyEggs() public view returns(uint256){
        return safeAdd(claimedEggs[msg.sender],getEggsSinceLastHatch(msg.sender));
    }
    function lastHatch(address adr) public view returns(uint256){
        return lastHatch[adr];
    }
    function tokenContract() public constant returns(ShrimpsToken){
        return tokenContract;
    }
    function claimedEggs(address adr) public view returns(uint256){
        return claimedEggs[adr];
    }
    function hatcheryShrimp(address adr) public view returns(uint256){
        return hatcheryShrimp[adr];
    }
    function calculateEggBuySimple(uint256 eth) public view returns(uint256){
        return calculateEggBuy(eth, tokenContract.totalSupply());
    }
    function calculateEggSell(uint256 eggs) public view returns(uint256){
        return calculateTrade(eggs,marketEggs,getContractDividends());
    }
    function referrals(address _referral) public view returns(address){
        return referrals[_referral];
    }
    function getContractDividends() public view returns(uint256){
        return tokenContract.balanceOf(address(this));
    }
    function myShrimp() public view returns(uint256){
        return hatcheryShrimp[msg.sender];
    }
    function getEggsSinceLastHatch(address adr) public view returns(uint256){
        uint256 secondsPassed=min(EGGS_TO_HATCH_1SHRIMP,SafeMath.sub(now,lastHatch[adr]));
        return SafeMath.mul(secondsPassed,hatcheryShrimp[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function STARTING_SHRIMP() public view returns(uint256){
        return EGGS_TO_HATCH_1SHRIMP;
    }
    function reinvest() public {
        require(tokenContract.transfer(this, tokenContract.balanceOf(msg.sender)));
    }
    function () external payable{

    }
}

// dropped 3 malformed fragment(s) from the model output
