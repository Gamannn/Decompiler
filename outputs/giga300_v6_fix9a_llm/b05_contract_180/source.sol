pragma solidity ^0.4.18;

contract Ownable { }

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

contract Crowdsale {
    using SafeMath for uint256;
    address public beneficiary;
    Token public token;
    uint256 public tokenPrice;
    uint256 public deadline;
    uint256 public goalInEthers;
    uint256 public amountRaised;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) public tokenBalanceOf;
    Oferta public oferta;
    bool public crowdsaleClosed;
    bool public goalReached;
    enum Oferta {OFFER1, OFFER2, OFFER3, OFFER4, OFFER5, OFFER6, OFFER7, OFFER8, OFFER9, OFFER10}
    event GoalReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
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

    uint256 totalSupply_;

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract StandardToken is ERC20, BasicToken, Crowdsale {
    mapping (address => mapping (address => uint256)) internal allowed;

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
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function recalcFlags() public afterDeadline {
        if (token.balanceOf(this) > 0) {
            crowdsaleClosed = true;
        }
        if (amountRaised < goalInEthers) {
            goalReached = false;
        }
    }
    function transferRemainingTokens() public {
        require(crowdsaleClosed);
        require(msg.sender == beneficiary);

        token.transfer(beneficiary, token.balanceOf(this));
    }
    function recalcTokenPrice() public {
        uint256 tokenBalance = token.balanceOf(this);

        if(tokenBalance > 15000000000000000000000000){
            tokenPrice = 10000000000000000000000000;
        }else if(tokenBalance > 10000000000000000000000000){
            tokenPrice = 15000000000000000000000000;
        }
    }
    function receiveApproval(address _spender, uint256 _amount, address _token, bytes _data) public {
        require(!crowdsaleClosed && !goalReached);

        uint256 tokenAmount = tokenBalanceOf[_spender];

        require(token == ERC20(_token) && tokenAmount == _amount);

        require(balanceOf[_spender] > 0);

        token.transferFrom(_spender, this, tokenAmount);

        _spender.transfer(balanceOf[_spender]);

        balanceOf[_spender] = 0;
        tokenBalanceOf[_spender] = 0;

        emit FundTransfer(_spender, balanceOf[_spender], false);
    }
    function transferGainedEther() public afterDeadline {
        require(msg.sender == beneficiary);

        if (beneficiary.send(this.balance)) {
            emit FundTransfer(beneficiary, this.balance, false);
        }
    }
    function () payable public {
        require(!crowdsaleClosed);

        uint256 weiAmount = msg.value;
        uint256 tokens = weiAmount.mul(tokenPrice).div(tokenPrice);

        require(token.balanceOf(this) >= tokens);

        amountRaised = amountRaised.add(weiAmount);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(weiAmount);
        tokenBalanceOf[msg.sender] = tokenBalanceOf[msg.sender].add(tokens);

        emit FundTransfer(msg.sender, weiAmount, true);

        token.transfer(msg.sender, tokens);

        recalcTokenPrice();
    }
}

contract Token is StandardToken, Ownable {

    string public constant name = "BitCoin";
    string public constant symbol = "BTC";
    uint8 public constant decimals = 18;

    function Token() public {
        totalSupply_ = 100000000000000000000000000;
        balances[msg.sender] = totalSupply_;
        emit Transfer(0x0, msg.sender, totalSupply_);
    }
}

