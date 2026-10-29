pragma solidity ^0.4.11;

contract ERC20Basic {
  uint256 public totalSupply;
  function balanceOf(address who) constant returns (uint256);
  function transfer(address to, uint256 value) returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

library SafeMath {
  function mul(uint256 a, uint256 b) internal returns (uint256) {
    uint256 c = a * b;
    assert(a == 0 || c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal returns (uint256) {

    uint256 c = a / b;

    return c;
  }

  function sub(uint256 a, uint256 b) internal returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal returns (uint256) {
    uint256 c = a + b;
    assert(c >= a);
    return c;
  }
}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) constant returns (uint256);
  function transferFrom(address from, address to, uint256 value) returns (bool);
  function approve(address spender, uint256 value) returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
  using SafeMath for uint256;

  mapping(address => uint256) balances;

  function transfer(address _to, uint256 _value) returns (bool) {
    balances[msg.sender] = balances[msg.sender].sub(_value);
    balances[_to] = balances[_to].add(_value);
    Transfer(msg.sender, _to, _value);
    return true;
  }

  function balanceOf(address _owner) constant returns (uint256 balance) {
    return balances[_owner];
  }

}

contract StandardToken is ERC20, BasicToken {

  mapping (address => mapping (address => uint256)) allowed;

  function transferFrom(address _from, address _to, uint256 _value) returns (bool) {
    var _allowance = allowed[_from][msg.sender];

    balances[_to] = add(balances[_to], _value);
    balances[_from] = sub(balances[_from], _value);
    allowed[_from][msg.sender] = sub(_allowance, _value);
    Transfer(_from, _to, _value);
    return true;
  }

  function approve(address _spender, uint256 _value) returns (bool) {

    require((_value == 0) || (allowed[msg.sender][_spender] == 0));

    allowed[msg.sender][_spender] = _value;
    Approval(msg.sender, _spender, _value);
    return true;
  }

  function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
    return allowed[_owner][_spender];
  }

  function add(uint256 x, uint256 y) internal returns (uint256 z) {
      assert((z = x + y) >= x);
  }

  function sub(uint256 x, uint256 y) internal returns (uint256 z) {
      assert((z = x - y) <= x);
  }

}

contract ShpToken is StandardToken, SafeMath {

    string public name;
    string public symbol;
    uint public decimals;

    address public minter;

    event Mint(address indexed to, uint amount);

    modifier onlyMinter { if (msg.sender != minter) throw; _ }

    function ShpToken(string _name, string _symbol, uint _decimals) {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
        minter = msg.sender;
    }

    function mint(address _to, uint _amount) onlyMinter returns (bool success) {
        require(_to != 0);
        balances[_to] = safeAdd(balances[_to], _amount);
        totalSupply = safeAdd(totalSupply, _amount);
        Mint(_to, _amount);
        return true;
    }
}

contract ShpCrowdsale {
    address public owner;
    address public newOwner;
    ShpToken public shp;
    address public trustee;
    address public etherEscrowAddress;
    address public bountyAddress;
    address public trusteeAddress;
    uint public founderTokenCount;
    uint public reserveTokenCount;
    uint public shpExchangeRate;
    bool public closed = false;
    bool public paused = false;
    bool public allowTransfer = false;
    mapping (address => bool) public approvedAddresses;
    uint public etherPaid;
    uint public totalContributions;
    uint public minPresaleContributionEther;
    uint public maxPresaleContributionEther;
    uint public minDiscountEther;
    uint public firstTierDiscountUpperLimitEther;
    uint public secondTierDiscountUpperLimitEther;
    uint public thirdTierDiscountUpperLimitEther;
    uint public FOURTH_TIER_DISCOUNT = 30;
    uint public THIRD_TIER_DISCOUNT = 20;
    uint public SECOND_TIER_DISCOUNT = 10;
    uint public FIRST_TIER_DISCOUNT = 5;
    uint public BOUNTY_EXCHANGE_SHARE = 10;
    uint public CALLER_EXCHANGE_SHARE = 40;
    uint public FOUNDER_EXCHANGE_SHARE = 20;
    uint public RESERVE_EXCHANGE_SHARE = 30;
    uint public MIN_GAS_PRICE = 1 finney;
    uint public MAX_GAS_PRICE = 500 finney;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event TokenPurchase(address indexed purchaser, address indexed beneficiary, uint value, uint amount);
    event TokenDestroyed(address indexed burner, uint indexed value);
    modifier onlyOwner { if (msg.sender != owner) throw; _ }
    modifier onlyClosed { if (!closed) throw; _ }
    modifier onlyPaused { if (!paused) throw; _ }
    modifier onlyUnpaused { if (paused) throw; _ }
    modifier onlyApproved { if (!approvedAddresses[msg.sender]) throw; _ }
    modifier onlyTrustee { if (msg.sender != trusteeAddress) throw; _ }
    modifier onlyEtherEscrow { if (msg.sender != etherEscrowAddress) throw; _ }
    modifier onlyBounty { if (msg.sender != bountyAddress) throw; _ }
    event TokenMinted(address indexed beneficiary, uint amount);
    event Closed();

    function setAllowTransfer(bool _allowTransfer) onlyOwner {
        allowTransfer = _allowTransfer;
    }
    function mintTokens(uint tokenAmount, address beneficiary) onlyOwner {
        shp.mint(beneficiary, tokenAmount);
        TokenMinted(beneficiary, tokenAmount);
    }
    function pauseContribution() onlyOwner {
        paused = true;
    }
    function onTransfer(address _from, address _to, uint _value) constant returns (bool) {
        return allowTransfer;
    }
    function setShpExchangeRate(uint _shpExchangeRate) onlyOwner {
        shpExchangeRate = _shpExchangeRate;
    }
    function transferOwnership(address newOwnerAddress, address newContractOwnerAddress) onlyOwner onlyUnpaused {
        require(newOwnerAddress != 0);
        require(newContractOwnerAddress != 0);
        OwnershipTransferred(owner, newOwnerAddress);
        owner = newOwnerAddress;
        ShpToken(shp).changeOwner(newContractOwnerAddress);
    }
    function pegEtherValues(
        uint _minPresaleContribution,
        uint _maxPresaleContribution,
        uint _minDiscount,
        uint _firstTierDiscountUpperLimit,
        uint _secondTierDiscountUpperLimit,
        uint _thirdTierDiscountUpperLimit
    ) onlyOwner {
        minPresaleContributionEther = _minPresaleContribution;
        maxPresaleContributionEther = _maxPresaleContribution;
        minDiscountEther = _minDiscount;
        firstTierDiscountUpperLimitEther = _firstTierDiscountUpperLimit;
        secondTierDiscountUpperLimitEther = _secondTierDiscountUpperLimit;
        thirdTierDiscountUpperLimitEther = _thirdTierDiscountUpperLimit;
    }
    function onApprove(address _token, address _spender, uint _value) constant returns (bool) {
        return allowTransfer;
    }
    function changeOwner(address _newOwner) onlyOwner {
        if (_newOwner != owner) {
            owner = _newOwner;
        }
    }
    function resumeContribution() onlyOwner {
        paused = false;
    }
    function destroyTokens(uint _value, address _burner) onlyOwner {
        shp.destroy(_value, _burner);
    }
    function closeSale() onlyOwner {
        closed = true;
        Closed();
    }
    function proxyPayment(address) payable returns (bool) {
        return true;
    }
    function setShp(ShpToken _shp) onlyOwner {
        shp = _shp;
    }
}

