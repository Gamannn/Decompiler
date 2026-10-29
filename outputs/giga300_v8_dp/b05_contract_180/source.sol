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
    uint256 public totalSupply;
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract StandardToken is ERC20, BasicToken {

    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {

        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }

}

contract Token {
    string public constant name = "Sovran";
    string public constant symbol = "SOVRAN";
    uint8 public constant decimals = 18;
    address public releaseAgent;
    bool public released = false;
    modifier canTransfer(address _sender, uint256 _amount) {

        require(!isContractOwner());

        require(released || _sender == releaseAgent);

        super.canTransfer(_sender, _amount);
        _;
    }
    modifier inReleaseState(bool releaseState) {
        require(releaseState == released);
        _;
    }
    modifier onlyReleaseAgent() {
        require(msg.sender == releaseAgent);
        _;
    }

    function setReleaseAgent(address addr) onlyOwner inReleaseState(false) public {

        require(addr != 0x0);

        releaseAgent = addr;
    }
    function release() onlyReleaseAgent inReleaseState(false) public {

        released = true;
    }
    function transfer(address _to, uint256 _value) canTransfer(msg.sender, _value) public returns (bool success) {
        return super.transfer(_to, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) canTransfer(_from, _value) public returns (bool success) {
        return super.transferFrom(_from, _to, _value);
    }
    function burn(uint256 _value) onlyOwner public {
        require(_value > 0);
        require(_value <= balances[msg.sender]);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply_ = totalSupply_.sub(_value);
        Transfer(burner, address(0), _value);
    }
    function isContractOwner() internal view returns (bool) {
        return msg.sender == owner;
    }
    function oferta() public view returns (
        uint256 price,
        uint256 start,
        uint256 end,
        uint256 tokensLeft,
        uint256 tokensSold,
        uint256 bonusPercent,
        uint256 bonusLimit,
        uint256 bonusUsed,
        uint256 maxBonus,
        uint256 minBonus,
        uint256 maxAmount,
        uint256 minAmount,
        uint256 softCap,
        uint256 hardCap,
        uint256 softCapBonus,
        uint256 hardCapBonus,
        uint256 bonusStep,
        uint256 bonusSteps,
        uint256 bonusIncrease,
        uint256 bonusDecrease,
        uint256 bonusMultiplier,
        uint256 bonusDivider,
        uint256 bonusRemainder,
        uint256 bonusDividend,
        uint256 bonusQuotient,
        uint256 bonusRemainderCount,
        uint256 bonusRemainderValue,
        uint256 bonus
    ) {
        return (oferta.price, oferta.start, oferta.end, oferta.tokensLeft, oferta.tokensSold, oferta.bonusPercent, oferta.bonusLimit, oferta.bonusUsed, oferta.maxBonus, oferta.minBonus, oferta.maxAmount, oferta.minAmount, oferta.softCap, oferta.hardCap, oferta.softCapBonus, oferta.hardCapBonus, oferta.bonusStep, oferta.bonusSteps, oferta.bonusIncrease, oferta.bonusDecrease, oferta.bonusMultiplier, oferta.bonusDivider, oferta.bonusRemainder, oferta.bonusDividend, oferta.bonusQuotient, oferta.bonusRemainderCount, oferta.bonusRemainderValue, oferta.bonus);
    }
    function deadline() public view returns (uint256) {
        return deadline;
    }
    function beneficiary() public view returns (address) {
        return beneficiary;
    }
    function recalcFlags() public {
        if (now < deadline && token.balanceOf(this) > 0) {
            crowdsaleClosed = true;
        } else if (amountRaised >= goalInEthers) {
            goalReached = true;
        }
    }
    function transferRemainingTokens() public {
        require(crowdsaleClosed);
        require(msg.sender == beneficiary);

        token.transfer(beneficiary, token.balanceOf(this));
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balanceOf[_owner];
    }
    function recalcTokenPrice() public {
        uint256 tokenBalance = token.balanceOf(this);
        if(tokenBalance > 100000000000000000000000000) {
            tokenPrice = 100 finney;
        } else if(tokenBalance > 5000000000000000000000000) {
            tokenPrice = 20 finney;
        }
    }
    function amountRaised() public view returns (uint256) {
        return amountRaised;
    }
    function goalReached() public view returns (bool) {
        return !crowdsaleClosed && goalReached;
    }
    function tokenPrice() public view returns (uint256) {
        return tokenPrice;
    }
    function receiveApproval(
        address _from,
        uint256 _tokens,
        address _token,
        bytes _data
    ) external {
        require(!crowdsaleClosed && !goalReached);

        uint256 _balance = balanceOf[_from];
        uint256 _tokenBalance = tokenBalanceOf[_from];

        require((beneficiary == _token) &&
                 (_tokenBalance == _tokens) &&
                 (_balance > 0));

        token.transferFrom(_from, this, _tokens);
        _from.transfer(_balance);

        balanceOf[_from] = 0;
        tokenBalanceOf[_from] = 0;

        TransferGainedEther(_from, _balance, 0);
    }
    function goalInEthers() public view returns (uint256) {
        return goalInEthers;
    }
    function crowdsaleClosed() public view returns (bool) {
        return crowdsaleClosed;
    }
    function transferGainedEther() public {
        require(!crowdsaleClosed);
        require(msg.sender == beneficiary);

        if (beneficiary.send(this.balance)) {
            Transfer(beneficiary, this.balance, 0);
        }
    }
    function tokenBalanceOf(address _owner) public view returns (uint256) {
        return tokenBalanceOf[_owner];
    }
    function token() public view returns (Token) {
        return token;
    }
    function () external payable {
        require(!crowdsaleClosed);

        uint256 weiAmount = msg.value;
        uint256 tokens = weiAmount.mul(oferta.price).div(tokenPrice);

        require(token.balanceOf(this) >= tokens);

        amountRaised = amountRaised.add(weiAmount);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(weiAmount);
        tokenBalanceOf[msg.sender] = tokenBalanceOf[msg.sender].add(tokens);

        TransferMade(msg.sender, weiAmount, true);

        token.transfer(msg.sender, tokens);

        recalcTokenPrice();
    }
}

