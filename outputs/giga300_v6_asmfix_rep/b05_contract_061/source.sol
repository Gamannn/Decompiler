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

contract Crowdsale {
    using SafeMath for uint256;
    address public owner;
    uint256 public icoStartBlock;
    uint256 public icoStartTime;
    ERC20Token public crowdSale;
    Executor public executor;
    uint256 public purchaseCap;
    uint256 public minimumContribution;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event TokenPurchase(address indexed purchaser, address indexed beneficiary, uint256 value, uint256 amount);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
}

contract StandardToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => mapping (address => uint256)) internal allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value > 0);
        require(_value <= balances[_from]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }

}

contract ERC20Token {
    string public name;
    string public symbol;
    uint8 public decimals;
    event TokenWithdrawal(ERC20Basic indexed token, uint256 amount);
    event ChangeMinimumContribution(uint256 _minimumContribution);

    function ERC20Token(string _name, string _symbol, uint8 _decimals) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value > 0);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);

        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        return super.approve(_spender, _value);
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function changePurchaseCap(uint256 _purchaseCap) external {
        require(executor == msg.sender || owner == msg.sender);
        purchaseCap = _purchaseCap;
        PurchaseCapChanged(purchaseCap);
    }
    function withdrawTokens(ERC20Basic token) onlyOwner public {
        uint256 balance = token.balanceOf(this);
        require(token.transfer(owner, balance));
        TokenWithdrawal(token, balance);
    }
    function changeCrowdSale(address _crowdSale) external {
        require(executor == msg.sender || owner == msg.sender);
        crowdSale = ERC20Token(_crowdSale);
        ChangeCrowdSale(_crowdSale);
    }
    function ChangeCrowdSale(address _newCrowdSale) internal;
    function withdrawEther() external onlyOwner {
        require(this.balance != 0);
        owner.transfer(this.balance);
        Withdrawal(owner, this.balance);
    }
    function changeICOStartTime(uint256 _startTime) external {
        require(executor == msg.sender || owner == msg.sender);
        icoStartTime = _startTime;
        emit ICOStartTimeChanged(_startTime);
    }
    function ICOStartTimeChanged(uint256 _startTime) internal;
    function changeMinimumContribution(uint256 _minimumContribution) external {
        require(executor == msg.sender || owner == msg.sender);
        minimumContribution = _minimumContribution;
        ChangeMinimumContribution(minimumContribution);
    }
    function changeExecutor(Executor _executor) external onlyOwner {
        executor = _executor;
        ChangeExecutor(executor);
    }
    function buyICO() public payable {
        if (icoStartBlock == 0 || block.number < icoStartBlock) {
            return;
        }
        if (icoStartTime == 0 || now < icoStartTime) {
            return;
        }
        if (this.balance < minimumContribution) {
            return;
        }
        uint256 weiAmount = msg.value;
        uint256 tokens = weiAmount.mul(1 ether).div(purchaseCap);
        crowdSale.transfer(executor, tokens);
        TokenPurchase(msg.sender, executor, weiAmount, tokens);
    }
    function changeICOStartBlock(uint256 _icoStartBlock) external {
        require(executor == msg.sender || owner == msg.sender);
        icoStartBlock = _icoStartBlock;
        emit ICOStartBlockChanged(_icoStartBlock);
    }
    function ICOStartBlockChanged(uint256 _icoStartBlock) external;
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

