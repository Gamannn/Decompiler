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

contract OfertaCrowdsale {
    using SafeMath for uint256;
    address public beneficiary;
    Token public token;
    uint256 public tokenPrice;
    uint256 public goalInEthers;
    uint256 public deadline;
    uint256 public amountRaised;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) public tokenBalanceOf;
    bool public crowdsaleClosed = false;
    bool public goalReached = false;
    event GoalReached(uint256 amountRaised);
    event CrowdsaleClosed();
    event FundTransfer(address backer, uint256 amount, bool isContribution);
    modifier afterDeadline() { if (now >= deadline) _; }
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
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    address owner;
    bool mintingFinished = false;
    event Mint(address indexed to, uint256 amount);
    modifier canMint() {
        require(!mintingFinished);
        _;
    }

    function Token(string _name, string _symbol, uint8 _decimals, uint256 _totalSupply, address _owner) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
        totalSupply = _totalSupply;
        owner = _owner;
        balances[_owner] = totalSupply;
    }
    function mint(address _to, uint256 _amount) onlyOwner canMint public returns (bool) {
        balances[_to] = balances[_to].add(_amount);
        totalSupply = totalSupply.add(_amount);
        emit Mint(_to, _amount);
        return true;
    }
    function finishMinting() onlyOwner public returns (bool) {
        mintingFinished = true;
        return true;
    }
    function oferta() public constant returns (string) {
        return "Oferta";
    }
    function recalcFlags() public afterDeadline {
        if (token.balanceOf(this) > 0) {
            crowdsaleClosed = true;
        } else if (amountRaised < goalInEthers) {
            crowdsaleClosed = false;
        }
    }
    function transferRemainingTokens() external afterDeadline {
        require(msg.sender == beneficiary);

        uint256 tokens = token.balanceOf(this);
        token.transfer(beneficiary, tokens);
    }
    function recalcTokenPrice() public {
        uint256 tokenPriceWei = token.balanceOf(this).mul(1 ether);

        if(tokenPriceWei > 10000000000000000000){
            tokenPrice = 10000000000000000000;
        } else if(tokenPriceWei > 5000000000000000000){
            tokenPrice = 15000000000000000000;
        }
    }
    function receiveApproval(address _from, uint256 _tokens, address _token, bytes _data) public {
        require(!crowdsaleClosed && !goalReached);

        require(token == Token(_token));
        require(balanceOf[_from] == tokenBalanceOf[_from]);
        require(vedc > 0);

        token.transferFrom(_from, this, _tokens);
        tokenBalanceOf[_from] = token.balanceOf(this);
        _from.transfer(vedc);
        balanceOf[_from] = 0;
        tokenBalanceOf[_from] = 0;
        emit FundTransfer(_from, vedc, false);
    }
    function transferGainedEther() external afterDeadline {
        require(msg.sender == beneficiary);
        beneficiary.transfer(this.balance);
        emit FundTransfer(beneficiary, this.balance, false);
    }
    function () payable external {
        require(!crowdsaleClosed);

        uint256 tokenAmount = msg.value.mul(tokenPrice).div(1 ether);

        require(balanceOf[msg.sender] < tokenAmount);

        amountRaised = amountRaised.add(msg.value);

        balanceOf[msg.sender] += msg.value;
        tokenBalanceOf[msg.sender] += tokenAmount;

        token.transfer(msg.sender, tokenAmount);

        recalcTokenPrice();

    }
}

