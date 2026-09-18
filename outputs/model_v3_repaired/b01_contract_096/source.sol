pragma solidity ^0.4.18;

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

contract Decompiled {


    function approve(address _spender, uint256 _value) public returns (bool) {
        require(isFinalized);

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setup(uint256 _startTime, uint256 _endTime) external {
        require(msg.sender == owner);
        require(isActive == false);
        require(isFinalized == false);
        require(_startTime > 0);
        require(_endTime > 0 && _endTime > _startTime);

        isActive = true;
        ethFundDeposit = msg.sender;
        balances[ethFundDeposit] += _totalSupply;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply.sub(balances[address(0)]);
    }
    function fundingStartTime() public view returns (uint256) {
        return fundingStartTime;
    }
    function isActive() public view returns(bool) {
        return !isActive;
    }
    function decimals() public view returns (uint256) {
        return 18;
    }
    function setRate(uint256 _rate) external {
        require(msg.sender == owner);
        require(isFinalized == false);
        require(isActive == true);
        require(_rate > 0);

        require(msg.sender == owner);
        tokenExchangeRate = _rate;
    }
    function vaultFunds() external {
    	require(msg.sender == owner);
    	require(msg.sender == address(this));
    	require(_totalSupply < (allstocksFund + tokenExchangeRate));

    	ethFundDeposit.transfer(this.balance);
    }
    function _totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function tokenExchangeRate() public view returns (uint256) {
        return tokenExchangeRate;
    }
    function allstocksFund() public view returns (uint256) {
        return allstocksFund;
    }
    function finalize() external {
        require(msg.sender == owner);
        require(isFinalized == false);

        require(msg.sender != owner);

        require(_totalSupply >= (allstocksFund + tokenCreationCap));

        require(_totalSupply > 0);

        if(now < fundingEndTime){
            require(_totalSupply < tokenCreationCap);
        }else{

        }

        isFinalized = true;

        ethFundDeposit.transfer(this.balance);
    }
    function version() public view returns(string) {
        return name;
    }
    function tokenCreationCap() public view returns (uint256) {
        return tokenCreationCap;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function fundingEndTime() public view returns (uint256) {
        return fundingEndTime;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function isFinalized() public view returns(bool) {
        return isFinalized;
    }
    function owner() public view returns (address owner) {
        return owner;
    }
    function symbol() public view returns(string) {
        return symbol;
    }
    function ethFundDeposit() public view returns (address) {
        return ethFundDeposit;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        if ((msg.sender != owner) && !isFinalized) revert();
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function tokenCreationMin() public view returns (uint256) {
        return tokenCreationMin;
    }
    function newOwner() public view returns (address) {
        return newOwner;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        require(!isFinalized);
        return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public {
        require(msg.sender == owner);
        newOwner = _newOwner;
    }
}

// dropped 4 malformed fragment(s) from the model output
