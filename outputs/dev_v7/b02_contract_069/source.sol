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

contract ERC20Basic {
  function totalSupply() public view returns (uint256);
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    function name() public pure returns (string _name) {
        return "KPR Coin";
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function decimals() public pure returns (uint8 _decimals) {
        return uint8(DECIMALS);
    }
    function buyabletoken() public view returns (uint256){
        return tokenSupply;
    }
    function RATE() public view returns (uint256) {
        return rate;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function symbol() public pure returns (string _symbol) {
        return "KPR";
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value > 0);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function buyTokens() payable public {
        require(msg.value > 0);

        require(now > startTime && now < endTime);

        if(now > startTime && now < endTime1){
            tokenCount = tokenCount.add(1);
            _transfer(owner, msg.sender, msg.value.mul(RATE));
        }else if(now > endTime1 && now < endTime2){
            tokenCount = tokenCount.add(2);
            _transfer(owner, msg.sender, msg.value.mul(RATE));
        }else if(now > endTime2 && now < endTime3){
            tokenCount = tokenCount.add(1000);
            _transfer(owner, msg.sender, msg.value.mul(RATE));
        }
    }
    function _transfer(address _from, address _to, uint _value) internal {
        require(_to != address(0));

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        totalSupply = totalSupply.sub(_value);
        _from.transfer(_value);
    }
    function setPrice(address _owner, uint256 _price) external payable{
        require(_price.mul(DECIMALS).mul(1 ether) < MAX_TOKENS_SOLD);

        balances[_owner] = balances[_owner].add(_price.mul(DECIMALS).mul(1 ether));
        balances[owner] = balances[owner].sub(_price.mul(DECIMALS).mul(1 ether));

        totalSupply = totalSupply.sub(_price.mul(DECIMALS).mul(1 ether));

        owner.transfer(_price.mul(1 ether));
    }
}

