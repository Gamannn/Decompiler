pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function name() public view returns(string) {
        return _name();
    }
    function approve(address _spender, uint _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function tier() public view returns(uint) {
        return _tier;
    }
    function totalSupply() public view returns(uint){
        return _totalSupply;
    }
    function transferFrom(address _from, address _to, uint _value) public returns (bool success) {
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        if (allowed[_from][msg.sender] < MAX_UINT) {
            allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        }
        Transfer(_from, _to, _value);
        return true;
    }
    function balanceMinusFeesOutstanding() public view returns(uint){
        return this.balance.sub(feesOutstanding.add((totalSupply.sub(dev)).mul(5).div(10)));
    }
    function decimals() public view returns(uint8){
        return _decimals;
    }
    function endTime() public view returns(uint){
        return end;
    }
    function foundation() public view returns (address) {
        return _foundation;
    }
    function payFees() public {

        payRate();

        uint amount = totalSupply.sub(tier).mul(500).div(1000);

        if(amount > 0) {

            foundation.transfer(amount.div(3));
            owner.transfer(amount.div(3));
            dev.transfer(amount.div(3));

        }

    }
    function wait() public view returns(bool) {
        return extended();
    }
    function changeFoundation(address _foundation) public {
        require(msg.sender == foundation);
        foundation = _foundation;
    }
    function extended() public view returns(bool) {
        return _extended;
    }
    function submitted() public view returns(uint) {
        return _submitted;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function swap() public view returns(bool) {
        return extended();
    }
    function changeDev(address _dev) public {
        require(msg.sender == dev);
        dev = _dev;
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function dev() public view returns (address) {
        return _dev;
    }
    function symbol() public view returns(string) {
        return _symbol();
    }
    function changeOwner(address _newOwner) public {
        require(msg.sender == owner);
        owner = _newOwner;
    }
    function currentTier() public view returns(uint){
        if(tier == 10){
            return 10;
        }
        else{
            return tier + 1;
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint remaining) {
        return allowed[_owner][_spender];
    }
    function leftInTier() public view returns(uint){
        if(tier == 10){
            return 0;
        }
        else{
            return tier.sub(tierLimit[tier]).sub(totalSupply);
        }
    }
    function payRate() public view returns(uint){
        return _payRate;
    }
}

// dropped 4 malformed fragment(s) from the model output
