pragma solidity ^0.5.0;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

contract Doggos {
    using SafeMath for uint256;
    mapping(address => uint256) balances;
    uint256 public totalSupply;
    string private constant _name = "CONDOGS";
    string private constant _symbol = "DOG";
    address public owner;
    uint256 public price;
    uint256 public collectedTokens;
    uint256 public startTime;
    uint256 public collectedEthers;
    uint256 public weiRaised;
    uint256 public tokensSold;
    uint256 public constant INITIAL_SUPPLY = 10000000;
    bool public isFinished;
    address private constant tokenOwner = 0xB30E79F1808Fc364432FA4C73B7E0A5Ba8C8FB02;
    event Transfer(
      address indexed from,
      address indexed to,
      uint256 value
    );
    event Approval(
      address indexed owner,
      address indexed spender,
      uint256 value
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function () external payable {
        require(now >= startTime);
        require(isFinished == false);
        uint256 tokens = msg.value.div(price).mul(100);
        assert(tokens >= 0);
        require(msg.value >= price);
        _mint(msg.sender, tokens);
    }
    function _mint(address account, uint256 amount) internal {
        require(account != address(0));

        balances[tokenOwner] = balances[tokenOwner].sub(amount);
        balances[account] = balances[account].add(amount);
        collectedTokens = collectedTokens.add(amount);
        weiRaised = weiRaised.add(msg.value);
        tokensSold = tokensSold.add(amount);
        collectedEthers = collectedEthers.add(msg.value);
        emit Transfer(tokenOwner, account, amount);
    }
    function name() public pure returns(string memory) {
        return _name;
    }
    function stop() external onlyOwner returns(bool){
      isFinished = true;
    }
    function approve(address spender, uint256 value) public returns (bool) {
      address msgSender = msg.sender;
      _approve(msgSender, spender, value);
      return true;
    }
    function _approve(address owner, address spender, uint256 amount) internal {
      require(owner != address(0));
      require(spender != address(0));

      allowances[owner][spender] = amount;
      emit Approval(owner, spender, amount);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
      require(_to != address(0));
      require(_value <= balances[_from]);
      require(_value.add(balances[_to]) >= balances[_to]);

      require(_value <= allowed[_from][msg.sender]);

      balances[_from] = balances[_from].sub(_value);
      balances[_to] = balances[_to].add(_value);
      allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
      emit Transfer(_from, _to, _value);
      return true;
    }
    function withdraw() public onlyOwner returns(bool){
      if(!isFinished){
        tokenOwner.transfer(weiRaised);
        return false;
      }else{
        weiRaised = 0;
        return true;
      }
    }
    function burn(uint256 _value) public {
      _burn(msg.sender, _value);
    }
    function _burn(address account, uint256 amount) internal {
      require(account != address(0));
      balances[account] = balances[account].sub(amount);
      totalSupply = totalSupply.sub(amount);
      emit Transfer(account, address(0), amount);
      emit Approval(account, address(0), 0);
    }
    function decreaseApproval(
      address _spender,
      uint256 _subtractedValue
    )
      public
      returns (bool)
    {
      uint256 oldValue = allowed[msg.sender][_spender];

      if (_subtractedValue > oldValue) {
        allowed[msg.sender][_spender] = 0;
      } else {
        allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
      }
      emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
      return true;
    }
    function balanceOf(address who) public view returns (uint256) {
      return balances[who];
    }
    function burnFrom(address _spender, uint256 _value) public {
      require(_value <= allowances[_spender][msg.sender]);

      balances[_spender] = balances[_spender].sub(_value);
      _burn(_spender, _value);
    }
    function symbol() public pure returns (string memory) {
        return _symbol;
    }
    function changePrice(uint256 newPrice) public onlyOwner {
        price = newPrice;
    }
    function tokenOwner() public view returns (address) {
        return tokenOwner;
    }
    function transfer(address to, uint256 amount) external returns (bool) {
        require(to != address(0));
        require(amount <= balances[msg.sender] && (balances[to].add(amount) >= balances[to]));

        balances[msg.sender] = balances[msg.sender].sub(amount);
        balances[to] = balances[to].add(amount);

        emit Transfer(msg.sender, to, amount);
        return true;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
      allowed[msg.sender][_spender] = (
        allowed[msg.sender][_spender].add(_addedValue));
      emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
      return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
      return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
      if (newOwner != address(0)) {
        owner = newOwner;
      }
    }
}

