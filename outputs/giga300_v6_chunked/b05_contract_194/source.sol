pragma solidity ^0.5.10;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract CoindogsToken {
    using SafeMath for uint256;
    mapping(address => uint256) balances;
    uint256 public totalSupply;
    mapping (address => mapping (address => uint256)) internal allowed;
    address public owner;
    string public constant name = "COINDOGS";
    string public constant symbol = "DOG";
    uint256 public constant INITIAL_SUPPLY = 1000000000;
    uint256 public price = 100000000000000000;
    uint256 public collectedTokens = 0;
    uint256 public collectedEthers = 0;
    uint256 public startTime;
    uint256 public weiRaised;
    uint256 public tokensSold;
    bool public isFinished = false;
    address payable public constant tokenOwner = 0xB30E79F1808FC364432FA4C73B7E0A5BA8C8FB02;
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    event Transfer(address indexed from, address indexed to, uint256 value);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function () external payable {
        require(now >= startTime);
        require(!isFinished);

        uint256 amount = msg.value.div(price).mul(1000000000000000000);
        uint256 bonusAmount = amount.mul(15).div(100);
        uint256 finalAmount = amount.add(bonusAmount);
        require(finalAmount < totalSupply);
        require(amount >= price);

        mint(msg.sender, amount);
    }
    function mint(address _to, uint256 _amount) internal {
        require(_to != address(0));
        require(_amount > 0);

        balances[tokenOwner] = balances[tokenOwner].sub(_amount);
        balances[_to] = balances[_to].add(_amount);
        totalSupply = totalSupply.sub(_amount);
        collectedEthers = collectedEthers.add(msg.value);
        weiRaised = weiRaised.add(msg.value);
        tokensSold = tokensSold.add(_amount);
        emit Transfer(tokenOwner, _to, _amount);
    }
    function stop() public onlyOwner returns (bool){
        isFinished = true;
        return true;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _value
    )
    public
    returns (bool)
    {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value + balances[_to] >= balances[_to]);

        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function withdraw() external onlyOwner returns(bool){
        if (!tokenOwner.send(collectedEthers)){
            return false;
        } else {
            collectedEthers = 0;
            return true;
        }
    }
    function decreaseApproval(
        address _spender,
        uint256 _subtractedValue
    )
    public
    returns (bool success) {
        uint256 oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function burnFrom(address _from, uint256 _value) external {
        require(_value <= allowed[_from][msg.sender]);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        _burn(_from, _value);
    }
    function _burn(address account, uint256 value) internal {
        require(account != address(0));
        require(value <= balances[account]);

        balances[account] = balances[account].sub(value);
        totalSupply = totalSupply.sub(value);
        emit Transfer(account, address(0), value);
        emit Transfer(account, address(0), value);
    }
    function changePrice(uint256 _price) external onlyOwner {
        price = _price;
    }
    function increaseApproval(
        address _spender,
        uint256 _addedValue
    )
    public
    returns (bool success)
    {
        allowed[msg.sender][_spender] = (
        allowed[msg.sender][_spender].add(_addedValue));
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      emit OwnershipTransferred(owner, newOwner);
      if (newOwner != address(0)) {
        owner = newOwner;
      }
    }
}

