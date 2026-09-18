pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(isFinalized);
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function setup(uint256 _tokenCreationCap, uint256 _tokenCreationMin) public payable{
    require(msg.sender == owner);
    require(isActive);
    require(isFinalized);
    require(msg.sender != owner);
    require(_tokenCreationCap > 0);
    require(_tokenCreationMin > 0 && _tokenCreationMin <= _tokenCreationCap);
    isFinalized = false;
    isActive = false;
    ethFundDeposit = msg.sender;
    tokenCreationCap = _tokenCreationCap;
    tokenCreationMin = _tokenCreationMin;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply.sub(balances[address(0)]);
    }
    function setRate(uint256 rate) public {
        require(msg.sender == owner);
        require(isFinalized);
        require(ethFundDeposit != address(0));
        require(rate > 0);
        require(msg.sender == owner);
        tokenExchangeRate = rate;
    }
    function finalize() public {
        require(msg.sender == owner);
        require(isFinalized == false);
        require(msg.sender == owner);
        require(_totalSupply >= tokenCreationCap.add(tokenCreationMin));
        require(_totalSupply > 0);
        require(fundingEndTime < now && _totalSupply < tokenCreationCap);
        isFinalized = true;
        ethFundDeposit.transfer(this.balance);
    }
    function version() public view returns(string) {
        return name;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        if(msg.sender == owner && isFinalized){
            return false;
        }
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        require(isFinalized);
        return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public {
        require(msg.sender == owner);
        newOwner = _newOwner;
    }
}

// dropped 3 malformed fragment(s) from the model output
