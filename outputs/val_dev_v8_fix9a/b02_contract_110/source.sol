pragma solidity ^0.4.18;

contract ERC20Basic { }

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    event Transfer(address, address, uint256);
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
}

contract ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes data) public;
}

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract StandardToken is ERC20, BasicToken {

    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] -= _value;
        balances[_to] += _value;
        allowed[_from][msg.sender] -= _value;
        Transfer(_from, _to, _value);
        return true;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }

    function increaseApproval (address _spender, uint _addedValue)
    public
    returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }

    function decreaseApproval (address _spender, uint _subtractedValue)
    public
    returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }

}

contract PreSale is BurnableToken {
    using SafeMath for uint256;
    address public preSaleContract;
    bool public saleOngoing = true;
    uint256 public saleLimit = 1000000 * (10 ** decimals);
    uint256 public alreadySold = 0;
    uint256 public firstWavePrice = 0.001 ether;
    uint256 public secondWavePrice = 0.002 ether;
    uint256 public thirdWavePrice = 0.003 ether;
    mapping (address => uint8) approvedForSale;
    event SaleStarted();
    event SaleStopped();
    modifier onlyPreSaleContract() {
        require(msg.sender == preSaleContract);
        _;
    }

    function PreSale(address _owner, address _preSaleContract) public {
        require(_owner != address(0));
        require(_preSaleContract != address(0));

        owner = _owner;
        preSaleContract = _preSaleContract;
    }
    function startSale() external onlyPreSaleContract {
        require(!saleOngoing);

        saleOngoing = true;
        saleLimit = 1000000 * (10 ** decimals);
        alreadySold = 0;
        emit SaleStarted();
    }
    function stopSale() external onlyPreSaleContract {
        require(saleOngoing);

        saleOngoing = false;
        emit SaleStopped();
    }
    function setSaleLimit(uint256 _limit) external onlyPreSaleContract {
        require(saleOngoing);

        saleLimit = _limit;
    }
    function setPrices(uint256 _firstWavePrice, uint256 _secondWavePrice, uint256 _thirdWavePrice) external onlyPreSaleContract {
        require(saleOngoing);

        firstWavePrice = _firstWavePrice;
        secondWavePrice = _secondWavePrice;
        thirdWavePrice = _thirdWavePrice;
    }
    function buyTokens(address beneficiary) external payable returns (uint256 tokenAmount) {
        require(saleOngoing);
        require(beneficiary != address(0));
        require(msg.value >= 0.001 ether);

        if (alreadySold < 500000 && msg.value >= firstWavePrice) {
            tokenAmount = safeDiv(safeMul(msg.value, 1000), firstWavePrice);
        } else if (alreadySold >= 500000 && alreadySold < 1000000 && msg.value >= secondWavePrice) {
            tokenAmount = safeDiv(safeMul(msg.value, 1000), secondWavePrice);
        } else if (alreadySold >= 1000000 && msg.value >= thirdWavePrice) {
            tokenAmount = safeDiv(safeMul(msg.value, 1000), thirdWavePrice);
        } else {
            revert();
        }

        if (approvedForSale[msg.sender] > 0) {
            tokenAmount += approvedForSale[msg.sender];
            delete approvedForSale[msg.sender];
        }

        if (tokenAmount > 0) {
            alreadySold += tokenAmount;
            balances[beneficiary] += tokenAmount;
            totalSupply += tokenAmount;
            Transfer(this, beneficiary, tokenAmount);
        }

        return tokenAmount;
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b > 0);
        uint256 c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function () external payable {
        require(saleOngoing);
        require(approvedForSale[msg.sender] == 0);

        uint256 amount = 0;
        if (approvedForSale[msg.sender] == 0) {
            if (approvedForSale[msg.sender] == 0) {
                amount = msg.value;
            } else if (approvedForSale[msg.sender] == 1) {
                amount = firstWavePrice;
            } else if (approvedForSale[msg.sender] == 2) {
                amount = secondWavePrice;
            } else if (approvedForSale[msg.sender] == 3) {
                amount = thirdWavePrice;
            } else {
                revert();
            }
        }

        require(msg.value >= amount);
        uint256 tokens = msg.value / amount;

        if (!saleOngoing || (tokens + balances[owner]) > totalSupply) {
            revert();
        }

        balances[owner] = safeSub(balanceOf(owner), tokens);
        balances[msg.sender] = safeAdd(balanceOf(msg.sender), tokens);
        totalSupply = safeSub(totalSupply, tokens);
        Transfer(owner, msg.sender, tokens);
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function name() public view returns (string _name) {
        return name_;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function pushToApproved(address buyer, uint8 amount) external returns (bool) {
        require(msg.sender == owner);

        approvedForSale[buyer] += amount;
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply - balances[address(0)];
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function decimals() public view returns (uint8 _decimals) {
        return 5;
    }
    function _totalSupply() public view returns (uint256) {
        return alreadySold;
    }
    function burnTokens(uint256 _amount) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_amount);
        balances[address(0)] = balances[address(0)].add(_amount);
        Transfer(msg.sender, address(0), _amount);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function owner() public view returns (address) {
        return owner;
    }
    function symbol() public view returns (string) {
        return "SNT";
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function setPreSaleContract(address _preSaleContract) external returns (bool) {
        require(msg.sender == owner);

        preSaleContract = _preSaleContract;
        return true;
    }
    function updateSaleStatus() external returns (bool) {
        require(msg.sender == owner);

        saleOngoing = !saleOngoing;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);

        ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _value, this, _extraData);
        return true;
    }
    function newOwner() public constant returns (address) {
        return owner;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function exchangeTokens() public returns (bool) {
        uint256 tokens = PreSale(preSaleContract).allowance(msg.sender, this);
        require(tokens > 0 && tokens == PreSale(preSaleContract).balanceOf(msg.sender));

        tokens = PreSale(preSaleContract).transferFrom(msg.sender, address(0), tokens);
        balances[owner] = balances[owner].sub(tokens);
        balances[msg.sender] = balances[msg.sender].add(tokens);
        Transfer(owner, msg.sender, tokens);

        return true;
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        newOwner = newOwner;
    }
}

contract BurnableToken is StandardToken, PreSale {

    event Burn(address indexed burner, uint256 value);

    function burn(uint256 _value) public {
        require(_value <= balances[msg.sender]);

        address burner = msg.sender;
        balances[burner] -= _value;
        totalSupply -= _value;
        Burn(burner, _value);
    }
}



